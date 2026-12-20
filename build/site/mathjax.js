// MathJax setup for pymdownx.arithmatex (generic mode); re-typesets on instant navigation.
window.MathJax = {
  tex: {
    inlineMath: [["\\(", "\\)"]],
    displayMath: [["\\[", "\\]"]],
    processEscapes: true,
    processEnvironments: true
  },
  options: {
    ignoreHtmlClass: ".*|",
    processHtmlClass: "arithmatex"
  }
};

// The table of contents copies heading text without the arithmatex wrapper, so headings
// with math showed raw TeX there. Mark those entries for MathJax, in text size.
function markTocMath() {
  document.querySelectorAll(".md-nav--secondary .md-nav__link .md-ellipsis").forEach((el) => {
    if (el.classList.contains("arithmatex") || !el.textContent.includes("\\(")) return;
    el.textContent = el.textContent.trim().replace(/\\d(frac|binom)/g, "\\$1");
    el.classList.add("arithmatex");
  });
}

document$.subscribe(() => {
  markTocMath();
  MathJax.startup.output.clearCache();
  MathJax.typesetClear();
  MathJax.texReset();
  MathJax.typesetPromise();
});
