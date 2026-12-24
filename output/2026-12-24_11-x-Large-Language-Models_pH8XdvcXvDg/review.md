# [11] RAG practical (Infocom news) - correctness review (Opus 5.5, 2026-12-24)

Checked against the two notebooks the lecture ran (`llms/04_rag/12_news_search/notebooks/1_articles_and_chunks.ipynb`,
`2_search_and_answer.ipynb`, saved outputs), deck 10 for the metrics, and frames of the recording. Times: raw / the planned
edit (studio_cuts_v1_plan.txt; they move with the final cut list).

## Clear mistakes

| Raw | Plan | Said | Correct | Evidence | Category |
|---|---|---|---|---|---|
| 0:34:10-0:34:20 | 23:09 (min 23) | MRR "looked at the sum of the reciprocals of the ranks the right articles got" | MRR takes only the first right article: 1/rank per question, averaged over the questions | Notebook 2, cell 11: "reciprocal rank is 1/2: the first right one is in second place. The average over all questions is the MRR"; deck 10 slide 32: "it only looks at the first correct chunk" | Wrong definition |

## Minor (probably not worth a note)

| Raw | Plan | Said | Correct | Evidence |
|---|---|---|---|---|
| 0:16:57 | 8:33 | "with a 1024 limit everything would fit" | 96.7% would fit; 100% only at 8192 | Notebook 1, cell 22 |
| 0:16:45 | 8:21 | "14.5% are above the 512 limit" | 14.4% | Notebook 1, cell 18 (rounding) |
| 0:46:59 | 32:16 | meaning search hit@10 "80%" | 0.78 | Notebook 2, cell 30 (rounding) |

## Checked and correct

- English 7 words = 10 ATE-2 tokens, Armenian 5 words = 13 (notebook 1).
- 90% of articles under 600 ATE-2 tokens, the longest about 37,000 (37,377).
- About 1,500-2,000 articles a month; the archive ends in early August 2026.
- E5 family: "passage: " / "query: " prefixes; leaving them out raises no error, only worse quality.
- The 40-token toy chunk: 9 tokens of header, 31 left; the next paragraph of 17 tokens would not fit.
- Chunks: smallest 35, median 281, mean about 300 (297), 90% under 481 tokens; blind 512-token cutting vs ours, about 20% (18%)
  ending mid-sentence with ours.
- recall@10 = 2/3 = 0.66 example; hit@10 by words 37% (0.37).
- normalize_embeddings=True turns the cosine into a plain dot product.
- 25,797 chunks ("26,000") in Weaviate; exact search is fine at 10-20k items (deck 09).
- No hybrid mix beat ATE-2 alone; leaving out "query: " hurt only a little (0.52 vs 0.51 recall@10).
- The chat model was GPT-6 Luna ("openai/gpt-6-luna" in the notebook's setup cell).
- The November 2026 question got "Տրամադրված հոդվածներում պատասխանը չկա։".
- Two models with 1024-dim vectors don't share a space unless trained together.
- Student t close to normal from about 30 samples (the usual rule of thumb).
