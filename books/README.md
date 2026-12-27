# Books
One sub-folder per book you work through. Each has its own runnable setup (so the book's code can be pasted in and run), a `work/` folder
mounted into the container, and `notes/` for what you learned and where the book and today's software differ.

| Book | Folder | Setup |
|---|---|---|
| *Delta Lake: The Definitive Guide* (O'Reilly) | [delta_lake_definitive_guide/](delta_lake_definitive_guide/) | Docker image from the book's repo (`delta_quickstart`) + JupyterLab |

**Adding a book:** copy an existing folder's layout (`README.md`, `docker-compose.yml` if it needs one, `work/`, `notes/chapter_log.md`).
**Keep the lab in mind:** `05_lakehouse/` is the multi-node Spark cluster for failure-mode labs; a book's own image is better for
following that book's snippets. Where a book chapter overlaps a lab script, link them in the chapter log.
