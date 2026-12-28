/* MathJax 3 config, loaded before tex-chtml.js in _includes/head.html.
   Inline: $...$ or \(...\). Display: $$...$$ or \[...\]. Write \$ for a literal dollar sign.
   Add course-specific macros below. */
window.MathJax = {
  tex: {
    inlineMath: [['$', '$'], ['\\(', '\\)']],
    displayMath: [['$$', '$$'], ['\\[', '\\]']],
    processEscapes: true,
    processEnvironments: true,
    packages: {'[+]': ['ams', 'newcommand', 'configmacros']},
    macros: {
      N: '\\mathbb{N}',
      Z: '\\mathbb{Z}',
      Q: '\\mathbb{Q}',
      R: '\\mathbb{R}',
      C: '\\mathbb{C}',
      floor: ['\\left\\lfloor #1 \\right\\rfloor', 1],
      ceil: ['\\left\\lceil #1 \\right\\rceil', 1],
      abs: ['\\left\\lvert #1 \\right\\rvert', 1],
      norm: ['\\left\\lVert #1 \\right\\rVert', 1],
      inner: ['\\left\\langle #1, #2 \\right\\rangle', 2]
    }
  },
  options: {
    skipHtmlTags: ['script', 'noscript', 'style', 'textarea', 'pre', 'code']
  }
};
