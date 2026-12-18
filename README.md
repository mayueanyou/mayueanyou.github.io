# Yue Ma: personal website

Source for https://mayueanyou.github.io, built with Jekyll on the [Academic Pages](https://github.com/academicpages/academicpages.github.io) theme and published by GitHub Pages on every push to `master`.

| Path | What it holds |
|---|---|
| `_pages/` | Home (`about.md`), Continual Learning, Robotics, Projects, Publications, CV |
| `_publications/` | One file per paper (front matter feeds the Publications and CV pages) |
| `_data/navigation.yml` | Header menu order |
| `_config.yml` | Site title, sidebar profile, theme settings |
| `files/publications/<paper>/` | Paper PDFs, posters, slides, BibTeX |
| `images/publications/<paper>/` | Figures used on the pages |
| `Personal_Statement/` | Resume/CV renderer and experience notes (not part of the website build) |

Preview locally with `docker compose up` (or `bundle exec jekyll serve`), then open http://localhost:4000.
