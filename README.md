# Blogging v3 with Quarto

Personal engineering blog by **Jithin Jaya Kumar** covering Python backend development, fintech systems, and applied AI. Built with [Quarto](https://quarto.org) and deployed to GitHub Pages.

- **Live site:** https://datapsyche.github.io/fastpages/
- **Repository:** https://github.com/datapsyche/fastpages

## Repository Structure

```text
.
├── _quarto.yml                 # Site metadata, navbar, footer, and build config
├── styles.scss                 # Custom white & red theme overrides (on top of flatly)
├── index.qmd                   # Home page with automatic post listing & category filters
├── about.qmd                   # Minimal profile page
├── posts/                      # Blog posts (one folder per post: index.md, index.qmd, or index.ipynb)
├── _freeze/                    # Cached notebook execution outputs (committed to avoid re-running in CI)
└── .github/workflows/
    └── publish.yml             # Renders site on push to master and publishes to gh-pages