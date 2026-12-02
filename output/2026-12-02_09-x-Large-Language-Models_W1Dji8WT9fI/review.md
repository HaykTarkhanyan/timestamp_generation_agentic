# [09] RAG part 2 - correctness review (Opus 5.5, 2026-12-02)

Checked against the deck `llms/04_rag/09_rag_hybrid_rerank.tex` (and its figures) and frames of the recording.
Times: raw recording / the planned edit (studio_cuts_v1_plan.txt; they move with the final cut list).

## Clear mistakes

| Raw | Plan | Said | Correct | Evidence | Category |
|---|---|---|---|---|---|
| 1:13:13-1:13:42 | 46:53 (min 47) | Reading the exact-search chart: "one search over all of them takes 1 second, 10 seconds, 100 seconds"; then "around 10,000 it runs in one second" | The axis is **milliseconds**: 4,000 chunks 0.34 ms, ~10,000 about 1 ms, a million about 100 ms | Slide 62 "Start by not building an index at all", figure `fig/l42_14_brute_force.pdf` (y axis "one exhaustive search (ms)"); the lecture itself said "40 ms + 100 ms" at raw 45:37 | Unit slip (x1000) |
| 1:19:56 | 53:15 (min 53) | "say we go from 512 bits to 128 bits, while recall drops from 100% to 97%" | **Bytes**: a 128-dim float32 vector is 512 B, int8 is 128 B | Slide 73 "Quantization: the same vectors, smaller" (bars labelled 512 B, 128 B) | Unit slip (x8) |

## Minor (probably not worth a note)

| Raw | Plan | Said | Correct | Evidence |
|---|---|---|---|---|
| 0:31:50 | 20:15 (min 20) | With k = 60 the first two places differ "as 1/60 and 1/61" | 1/61 and 1/62 (rank starts at 1, as he used for k = 0: 1/1, 1/2). The point (the gap is tiny) holds | Slide 29 "What the constant k is for": "rank 1 gives 0.0164 and rank 2 gives 0.0161" |

## Maybe ASR

| Raw | Plan | Caption | Slide |
|---|---|---|---|
| 1:05:44 | 39:26 | rev 4 "says the **two** bar should be raised to 3.2 after 20 minutes" | rev 4 "starts at **2.5** bar and is raised to 3.2 bar after twenty minutes". "երկուս" may be a clipped "երկուսուկես"; rev 2's 2.5 bar was said right |

## Checked and correct

- RRF: 2009 paper by Cormack and colleagues, k = 60 "fixed during a pilot investigation and not altered" (slide 31); k = 0 gives 1/1 vs 1/2, 10x for rank 10.
- Elasticsearch uses 60; Weaviate has no RRF by default since v1.24 and rescales (best 1, worst 0, then a weighted sum).
- MRR on the users' own words: BM25 0.2, embeddings 0.6, RRF 0.358 (slides: 0.206, 0.613, 0.358).
- Anthropic's Contextual Retrieval (2024) is an engineering post, not a peer-reviewed paper: said so.
- Cross-encoder costs: encode 40 ms, scan ~100 ms, a million pairs ~4 hours (slide: 3.7 h); GPU still minutes (slide: ~9 min on a V100).
- Cross-encoder input `[CLS] question [SEP] passage`, raw score with no fixed range (slide: -11.5 to +8.5).
- 10 million chunks at 384 dims in float32 = about 15 GB.
- IVF: 1 cluster 9% compared and missed, 2 clusters 22% and found; 20,000 vectors in 100 clusters: 1 cluster ~1% and half found, 3 clusters 3% and 98%.
- Quantization recall 100% -> 97% for int8.
- Two revisions: rev 2 (2019) is slightly more similar to the question than rev 4 (2024).
- Stage 1 recall, stage 2 precision; reranking cost linear in the candidates.
- The 10^14 slip at raw 1:13:29 was corrected on the spot ("hop hop hop... 10^4").
