# Travis Ratnaharan · Portfolio

[travharan.github.io](https://travharan.github.io/) serves static HTML from the root. The homepage uses an interactive particle wave and TR monogram. The first rangefinder chapter includes a timing model from bench.html. The PathLab demo on its project page is a separate recording pinned to the project repository.

## Editing the site

Use Python 3.9+ and Pandoc 2.17+ locally. On macOS with Homebrew, run `brew install pandoc` if needed.

1. Copy a file in `content/posts/` or `content/projects/`.
2. Keep the header lines together and leave a blank line before the Markdown body.
3. Run `python3 build.py` and then `python3 -m http.server 8000` from this directory. Visit http://localhost:8000/ and check new links.
4. Commit the source and generated HTML together. GitHub Pages only needs the static files. Remove the old generated folder manually if renaming or deleting an entry.

Posts use `YYYY-MM-DD-slug.md` and three header lines (title, topic, summary). Use unique slugs. The archive lists posts chronologically, oldest first. Use the underlying project date. Dates for the rangefinder chapters are reconstructed estimates ending on the report date. An optional two-digit prefix after the date orders same-day entries without changing their URL (for example, `2026-12-30-02-pathlab-crossings.md`). The latest three appear on the homepage. Keep drafts outside the repo until ready to share.

Projects use `01-slug.md` with a two-digit display order. The six header lines are title, category, technologies, GitHub repository name under TravHaran, illustration path relative to the root, and summary. Use a 400 by 220 illustration. For research updates, add a section to the project Markdown and link the paper, code or datasets there.

Edit the shared navigation, About section and page templates in `build.py`. Styling lives in `css/styles.css`. The web server must serve the site at the domain root.

For project posts, begin the title with the project name followed by an em dash and the article title. Rangefinder chapters use the `NN-rangefinder-slug` filename convention after the date. Keep the sequence numbers in order. The generator groups `pathlab-` and `rangefinder-` slugs into playlists, builds the chapter links and inserts the timing widget at the first chapter’s `<!--bench-->` marker. The build guide describes a proposed revision to the December 2020 instrument. Keep the distinction between calculated and measured results in future edits.

## Algo Fundamentals

Use a dated filename ending in `-algo-slug.md`. Begin the title with `Algo Fundamentals — `. The second line is the module name. Adjacent lessons with the same module name form one expandable group. The September 2024 to February 2025 study dates approximate reading order, so only months are displayed. A lesson summary and second-level headings feed the search index.

Use fenced C++ examples marked `cpp`, local illustrations from `figures/` and a closing quick check. Copy an existing lesson to preserve the zoom and disclosure controls. Interactive traces live in `study.js` and are attached by the matching `data-trace` value. The notes, illustrations, links and answer disclosures work without JavaScript.
