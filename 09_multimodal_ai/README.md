# Data engineering for multimodal AI (planned)

Placeholder plan. Nothing here is built yet. Written from general knowledge, not from any particular book.
If you own a book on the topic, put your own copy in `books/` (PDFs there stay out of git) and the lessons can be matched to it.

## 1. Files that are not tables
- **Learn:** Where images, audio, video and documents live (object storage) and the table that catalogs them: path, type, size, checksum.
- **Build:** Load a folder of public sample images and build a Delta catalog table for it.

## 2. Ingesting and cleaning media
- **Learn:** Finding new files, spotting broken and duplicate ones, pulling out metadata, safe re-runs.
- **Build:** An incremental bronze to silver job over the image folder.

## 3. Turning content into numbers (embeddings)
- **Learn:** What an embedding is, running a model in batches, versioning it, what it costs.
- **Build:** Embed the images with a small local model and store the vectors.

## 4. Vector search
- **Learn:** Finding similar items, what a vector index does, freshness.
- **Build:** A 'find pictures like this one' query.

## 5. Feature and training data pipelines
- **Learn:** Point-in-time correct data, reproducible dataset versions, labels.
- **Build:** Build a versioned training set and rebuild it exactly.

## 6. Scaling the pipeline
- **Learn:** GPUs versus CPUs, batch size, skew from large files, restarting after failure.
- **Build:** Tune the embedding job and record before and after.

## 7. Quality, safety and governance
- **Learn:** Sensitive content, deletion requests, lineage, monitoring drift.
- **Build:** Delete one person's data everywhere and prove it.

