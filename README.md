# Travis Ratnaharan · Portfolio

[travharan.github.io](https://travharan.github.io/) serves static HTML from the root. The only client script draws the homepage interactive particle wave and TR monogram. The PathLab demo on its project page is a separate recording pinned to the project repository.

## Editing the site

Use Python 3.9+ and Pandoc 2.17+ locally. On macOS with Homebrew, run `brew install pandoc` if needed.

1. Copy a file in `content/posts/` or `content/projects/`.
2. Keep the header lines together and leave a blank line before the Markdown body.
3. Run `python3 build.py` and then `python3 -m http.server 8000` from this directory. Visit http://localhost:8000/ and check new links.
4. Commit the source and generated HTML together. GitHub Pages only needs the static files. Remove the old generated folder manually if renaming or deleting an entry.

Posts use `YYYY-MM-DD-slug.md` and three header lines (title, topic, summary). Use unique slugs. The blog lists every post by filename, newest first. An optional two-digit prefix after the date orders same-day entries without changing their URL (for example, `2026-12-30-02-pathlab-crossings.md`). The latest three appear on the homepage. Keep drafts outside the repo until ready to share.

Projects use `01-slug.md` with a two-digit display order. The six header lines are title, category, technologies, GitHub repository name under TravHaran, illustration path relative to the root, and summary. Use a 400 by 220 illustration. For research updates, add a section to the project Markdown and link the paper, code or datasets there.

Edit the shared navigation, About section and page templates in `build.py`. Styling lives in `css/styles.css`. The web server must serve the site at the domain root.
