# My Data & Code Blog

A personal data-science blog built with [Quarto](https://quarto.org) and published
to GitHub Pages.

- Live site: https://datapsyche.github.io/fastpages/
- Repository: https://github.com/datapsyche/fastpages

## How it works

This repo is a **Quarto website** (`project: type: website` in `_quarto.yml`).
Blog posts live in the `posts/` folder. Each post is a directory containing
either an `index.md` (Markdown) or an `index.ipynb` (Jupyter notebook) file.
The homepage (`index.qmd`) lists every post automatically.

```
.
├── _quarto.yml        # Quarto website configuration
├── index.qmd          # Home page (post listing)
├── about.qmd          # About page
├── posts/             # Blog posts (one folder per post)
├── images/            # Shared images
├── img/               # Shared images
└── .github/workflows/
    └── publish.yml    # Renders + publishes to the gh-pages branch
```

## Writing a post

Create a folder inside `posts/` and add an `index.md` with front matter:

```yaml
---
title: "My Post"
description: "A short summary."
date: 2026-05-12
categories: [python]
---
```

Or drop a Jupyter notebook named `posts/<slug>/index.ipynb`. Quarto reads YAML
front matter from a `raw` cell at the top of the notebook.

## Local preview

```bash
quarto preview        # live preview at http://localhost:4848
quarto render         # build the site into _site/
```

## Deployment

Pushing to `master` triggers `.github/workflows/publish.yml`, which renders the
site and publishes it to the `gh-pages` branch via the Quarto GitHub Action.

In the GitHub repository settings, make sure **Pages → Source** is set to
**Deploy from a branch → `gh-pages` / `root`**.
