# Keep backslashes inside inline $...$ math intact.
#
# kramdown only treats $$...$$ as math. Inside a single-dollar span it applies
# its usual backslash escapes, so `\\` (matrix row break), `\{`, `\}`, `\|`,
# `\_`, `\!` and similar lose their backslash before MathJax sees them
# (e.g. $\{0\}$ renders as "0" and inline matrices collapse to one row).
# Bare _ * ' " [ ] | can also turn into emphasis, smart quotes (b' -> b’), tables or
# links. This hook doubles those backslashes and escapes those characters inside inline math before kramdown runs,
# so the source can keep the plain `$...$` convention from AGENTS.md.
# Ported from linear-algebra-self-learning. Lessons here were earlier run through
# tools/fix_inline_math.py, which pre-escaped some characters for kramdown
# (\\\\ for a line break, \' for a prime, \\# for #). Those are turned back
# into plain TeX first (unescape_legacy), so old and new sources render the same.
# Raw <details> blocks are skipped: kramdown does not parse them, so their
# math already reaches MathJax unchanged.
module InlineMathEscape
  ESCAPABLE = "\\.*_+-`()[]{}#!:|\"'$=<>".freeze
  PROTECT = "_*'\"[]|".freeze

  module_function

  # Undo the pre-escaping of tools/fix_inline_math.py: \\\\ -> \\, \' -> ', \\# -> \#.
  def unescape_legacy(math)
    # block form: in a gsub replacement string "\\\\" would mean one backslash
    math.gsub("\\\\\\\\") { "\\\\" }.gsub("\\'") { "'" }.gsub("\\\\#") { "\\#" }
  end

  def escape_math(math)
    math = unescape_legacy(math)
    out = +""
    i = 0
    while i < math.length
      c = math[i]
      n = math[i + 1]
      if c == "\\" && n && ESCAPABLE.include?(n)
        out << (n == "\\" ? "\\\\\\\\" : "\\\\#{n}")
        i += 2
      elsif PROTECT.include?(c)
        # bare _ * ' " [ ] | would become emphasis, smart quotes, links or tables
        out << "\\" << c
        i += 1
      else
        out << c
        i += 1
      end
    end
    out
  end

  def process(text)
    out = +""
    i = 0
    len = text.length
    at_line_start = true
    while i < len
      # fenced code block
      if at_line_start && text[i, 3] == "```"
        close = text.index(/^```[ \t]*$/, text.index("\n", i) || len)
        stop = close ? (text.index("\n", close) || len) : len
        out << text[i...stop]
        i = stop
        at_line_start = false
        next
      end
      # raw HTML block that kramdown does not parse (no markdown="1"):
      # escapes are not applied there, so leave it as written
      if at_line_start && text[i, 8] == "<details"
        eol = text.index("\n", i) || len
        unless text[i...eol].include?("markdown=")
          close = text.index("</details>", i)
          stop = close ? close + "</details>".length : len
          out << text[i...stop]
          i = stop
          at_line_start = false
          next
        end
      end
      c = text[i]
      if c == "`"
        j = text.index("`", i + 1)
        if j
          out << text[i..j]
          i = j + 1
          at_line_start = false
          next
        end
      elsif c == "\\" && text[i + 1] == "$"
        out << "\\$"
        i += 2
        at_line_start = false
        next
      elsif c == "$" && text[i + 1] == "$"
        j = text.index("$$", i + 2)
        stop = j ? j + 2 : len
        out << text[i...stop]
        i = stop
        at_line_start = false
        next
      elsif c == "$"
        j = i + 1
        while j < len
          break if text[j] == "$" && text[j - 1] != "\\"
          break if text[j] == "\n" && text[j + 1] == "\n"
          j += 1
        end
        if j < len && text[j] == "$"
          out << "$" << escape_math(text[(i + 1)...j]) << "$"
          i = j + 1
          at_line_start = false
          next
        end
      end
      out << c
      at_line_start = (c == "\n")
      i += 1
    end
    out
  end
end

Jekyll::Hooks.register [:documents, :pages], :pre_render do |doc|
  ext = doc.respond_to?(:extname) ? doc.extname : doc.ext
  next unless ext =~ /\A\.(md|markdown)\z/i
  doc.content = InlineMathEscape.process(doc.content)
end
