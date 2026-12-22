# LaTeX Preamble

This file contains LaTeX packages and commands that are automatically injected into the document compilation process.

In the [pinned publication build](../rendering_pipeline.md), Pandoc emits
the combined TeX before Template adds this project's fenced LaTeX. The
pinned Template's `infrastructure/rendering/_pdf_latex_helpers.py` extracts
the fence, and `infrastructure/rendering/_pdf_combined_preamble.py` inserts
it before `\begin{document}`.

For the combined PDF, Pandoc's Unicode-engine preamble loads
`unicode-math` before the inserted `\setmathfont{latinmodern-math.otf}`
directive. XeLaTeX compiles the assembled TeX. Inspect
`output/pdf/_combined_manuscript.tex` from the registered project
checkout to verify the order.

```latex
% Core mathematics
\usepackage{amsmath}
\usepackage{amssymb}
\usepackage{amsfonts}
\usepackage{amsthm}

% Document layout
\usepackage{geometry}
% Compact preprint geometry: keep a small print-safe frame while using the
% page width for figures and dense conceptual tables.
\geometry{left=0.15in,right=0.15in,top=0.24in,bottom=0.24in,includefoot}
\usepackage{float}
\usepackage{graphicx}

% Tables
\usepackage{booktabs}
\usepackage{longtable}
\usepackage{array}

% Code listings
\usepackage{listings}

% Typography and formatting
\usepackage{microtype}
\usepackage{xcolor}

% The manuscript is intentionally information-dense. Keep the title page's
% explicit sizes intact while giving the body a compact, readable baseline.
\AtBeginDocument{%
  \fontsize{9.5pt}{11.3pt}\selectfont
  \setlength{\parskip}{0.28em}
  \setlength{\abovedisplayskip}{0.45em}
  \setlength{\belowdisplayskip}{0.45em}
}

% Cross-references and citations
\usepackage{hyperref}
\hypersetup{
    colorlinks=true,
    allcolors=red
}
\usepackage[capitalise,noabbrev]{cleveref}
\usepackage{natbib}

% Use system font discovery for portable Unicode code listings.
\usepackage{fontspec}
\IfFontExistsTF{JuliaMono}
  {\setmonofont{JuliaMono}[Scale=MatchLowercase]}
  {\setmonofont{DejaVu Sans Mono}[Scale=MatchLowercase]}

% Math font for unicode-math: Latin Modern Math (TeX Live) has full BMP
% coverage including U+2223 (\mid), U+226A/226B (\ll/\gg), and the Greek/
% blackboard letters used in equations. Without an explicit \setmathfont,
% unicode-math falls back to lmroman text font which lacks several glyphs
% and emits "Missing character" warnings on every \mid in math mode.
\setmathfont{latinmodern-math.otf}
```
