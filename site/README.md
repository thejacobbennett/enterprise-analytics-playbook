# Live playbook reader

*Jacob Bennett · [Bulldog Analytics](https://bulldog-analytics.com/) · Enterprise Analytics Playbook*

The repository's Markdown documents and original illustrations are the source of truth. `index.html` provides a responsive documentation reader. It loads Markdown directly from the same GitHub Pages origin, so edits to existing chapters appear when Pages republishes.

- `brand/bulldog-mark.png`: original Bulldog Analytics paw-and-bar-chart mark supplied by Jacob Bennett, used for the reader's header, favicon and repository branding.
- `style.css`, `app.js`: reader, navigation, search, table of contents, themes, diagram viewer and accessible controls.
- `manifest.json`: generated document titles, navigation and pre-rendered workflow mappings.
- `diagrams/`: Graphviz renderings of the simple Markdown Mermaid flows, avoiding any runtime external rendering service. GitHub itself still uses the original editable Mermaid blocks.
- `vendor/marked.esm.js`: Marked 17.0.5, distributed under its included license (`vendor/MARKED-LICENSE.md`). It is a third-party dependency, not original portfolio code.

If chapters are added, renamed, retitled or Mermaid code changes, run `python site/build-index.py` with Graphviz (`dot`) installed and commit the resulting manifest and diagram assets. Changed flowchart sources that do not match the generated manifest remain visible as source code until rebuilt. The app fetches documents on demand and loads full-text search when requested, with no server, database, authentication or runtime third-party script dependency.

Preview locally from the repository root using `python -m http.server 8000`, then visit `http://localhost:8000/`. GitHub Pages serves the main branch root, with `.nojekyll` preserving the raw Markdown and files. The reader is for public reference content only.
