CodeSense
Developer tools
Python · FastAPI · RAG
CodeSense
art/search.svg
Ask a question across repositories and find the files behind the answer.

When I open an unfamiliar repository, I often know what I’m looking for long before I know what the author called it. I can ask “Where does a scan become a printable mesh?” even if I’ve never seen the function name.

We built CodeSense to bridge that gap. It pairs a natural-language answer with relevant source files so I can check the explanation against the implementation.

<iframe class="demo" src="https://www.youtube-nocookie.com/embed/_bPMY-AagAM" title="CodeSense project demo" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

[Watch the CodeSense demo on YouTube ↗](https://www.youtube.com/watch?v=_bPMY-AagAM)

## Giving a directory tree meaning

We model the repository as a tree with files at its leaves. The analysis pipeline uses function calls and summaries to describe what a file does. Keywords extracted from those descriptions give the search a vocabulary beyond filenames.

## Following a question back to code

CodeSense extracts keywords from the question, traverses the tree and retrieves matching annotations. The language model uses that context to answer. The API also supports batch searches, so I can ask the same question across several codebases and compare the files each returns.

[Watch the single-repository and multi-repository demos →](https://github.com/TravHaran/CodeSense#readme)
