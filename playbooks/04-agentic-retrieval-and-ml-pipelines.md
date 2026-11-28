# Playbook 04: Agentic Retrieval & ML Pipelines

1. **Offline Eval Before Portal Launch**: Build a deterministic local scorer (NDCG@K, MRR, Recall@K, F1) and schema validator before live submission opens.
2. **Two-Stage Retrieval + Rerank**: Combine lexical (BM25 / exact entity match) + dense/semantic candidates with strict deduplication and deterministic tie-breaking.
3. **Zero-Leakage Discipline**: Keep validation folds strictly isolated from feature-selection statistics and target encoding.
4. **Wire & Format Verification**: Round-trip test serialization + 5 adversarial malformed inputs before trusting any submission pipeline.
