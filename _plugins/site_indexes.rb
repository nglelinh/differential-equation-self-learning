# frozen_string_literal: true

# Site-wide indexes, computed ONCE per build.
#
# Layouts/includes used to rescan site.pages / site.posts for every
# page (e.g. `site.pages | where: ...` in the sidebar of each page), which is O(N^2).
# This generator runs after every other generator (RedirectGenerator and jekyll-feed included, so
# `lang` and `layout` are already final) and publishes the results in site.data:
#
#   chapter_pages_by_lang[lang]                    chapter index pages (layout: page), sorted by chapter
#   lang_posts_by_lang[lang]                       posts of that language
#   chapter_posts_by_lang_chapter[lang][key]       lessons of a chapter (key = chapter | plus: 0 | append: ""),
#                                                  sorted by date, then order
#   posts_by_lang_category[lang][category]         lessons sharing a category (previous/next lesson links)
#   chapter_sidebar_html[lang]                     rendered chapter rows of the sidebar (page outside any chapter)
#
# Everything is built with the same Liquid/Jekyll filters the templates used (where, sort, plus,
# relative_url, ...) so the results are identical to the old inline loops. Templates keep a
# fallback to the old loops when an index is missing.
#
# A post_write hook also writes .jekyll-cache/source_map.json (source .md -> built .html) so that
# tools/check_latex.py --files can check only the pages built from changed sources.

require "json"

module Jekyll
  class SiteIndexes < Generator
    safe true
    priority :lowest

    # Runs the Jekyll/Liquid filters outside of a template.
    class FilterRunner
      include Liquid::StandardFilters
      include Jekyll::Filters

      def initialize(site)
        @context = Liquid::Context.new({}, {}, { :site => site, :page => {} })
      end
    end

    def generate(site)
      f = FilterRunner.new(site)
      posts = site.posts.docs
      langs = Array(site.config["languages"]).map(&:to_s)
      langs |= site.pages.map { |p| p.data["lang"] }.compact.map(&:to_s)
      langs |= posts.map { |d| d.data["lang"] }.compact.map(&:to_s)
      langs.uniq!

      chapter_pages = {}
      lang_posts = {}
      chapter_posts = {}
      by_category = {}
      langs.each do |lang|
        in_lang = f.where(site.pages, "lang", lang)
        chapter_pages[lang] = f.sort(f.where(in_lang, "layout", "page"), "chapter")
        lang_posts[lang] = f.where(posts, "lang", lang)

        groups = {}
        lang_posts[lang].each do |post|
          key = f.append(f.plus(post.to_liquid["chapter"], 0), "")
          (groups[key] ||= []) << post
        end
        chapter_posts[lang] = groups.transform_values { |list| f.sort(f.sort(list, "date"), "order") }

        cats = {}
        lang_posts[lang].each do |post|
          Array(post.data["categories"]).each { |cat| (cats[cat] ||= []) << post }
        end
        by_category[lang] = cats.transform_values { |list| f.sort(f.sort(list, "date"), "order") }
      end

      site.data["chapter_pages_by_lang"] = chapter_pages
      site.data["lang_posts_by_lang"] = lang_posts
      site.data["chapter_posts_by_lang_chapter"] = chapter_posts
      site.data["posts_by_lang_category"] = by_category
      site.data["chapter_sidebar_html"] = build_chapter_sidebar(site, langs)
    end

    private

    # Chapter rows of the sidebar, rendered once per language for pages that belong to no chapter.
    def build_chapter_sidebar(site, langs)
      cache = {}
      langs.each do |lang|
        payload = site.site_payload
        payload["page"] = { "url" => "", "lang" => lang }
        payload["current_lang"] = lang
        payload["chapter_pages"] = site.data["chapter_pages_by_lang"][lang]
        payload["lang_posts"] = site.data["lang_posts_by_lang"][lang]
        payload["page_chapter_key"] = ""
        template = Liquid::Template.parse("{% include sidebar-chapters.html %}")
        cache[lang] = template.render!(payload, :registers => { :site => site, :page => payload["page"] })
      end
      cache
    end
  end

  # source .md -> built .html map for tools/check_latex.py --files
  Hooks.register :site, :post_write do |site|
    map = {}
    (site.pages + site.docs_to_write).each do |item|
      rel = item.respond_to?(:relative_path) ? item.relative_path : item.path
      next unless rel.to_s.end_with?(".md", ".markdown")
      dest = item.destination(site.dest)
      dest = dest[site.dest.length..-1] if dest.start_with?(site.dest)
      map[rel.to_s.sub(%r{\A/}, "")] = dest.sub(%r{\A/}, "")
    end
    dir = site.in_source_dir(site.config["cache_dir"] || ".jekyll-cache")
    FileUtils.mkdir_p(dir)
    File.write(File.join(dir, "source_map.json"), JSON.generate(map))
  end
end
