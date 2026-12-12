# [10] RAG part 3 - correctness review (Opus 5.5, 2026-12-12)

Checked against the deck `llms/04_rag/10_rag_generation_eval.tex` / `.pdf`, frames of the recording (one per 90 s) and, for the
distillation tangent (not in the deck), web sources. Times: raw recording / the planned edit (studio_cuts_v1_plan.txt;
they move with the final cut list).

## Clear mistakes

| Raw | Plan | Said | Correct | Evidence | Category |
|---|---|---|---|---|---|
| 1:55:45-1:55:50 | 1:20:37 (min 81) | E5's contrastive training ran "at a good low temperature, that is, with a small step" | Temperature is not the step size (learning rate). It divides the similarities in InfoNCE; at 0.01 the right passage only has to beat the others by a small margin (which he says right after, correctly) | Slide 91 "Why the vectors bunch up": "Contrastive training at temperature 0.01: the right passage only has to beat the others by a margin" | Wrong definition |
| 1:32:49, 1:34:27 | 59:38, 1:01:17 (min 61) | The numbers experiment is about models "of the same family", introduced with "a strong model of the same family teaches a smaller one" | Subliminal learning was found when teacher and student share the same base model; with different base models the trait did not transfer. The same-initialisation condition is also what the gradient explanation he gives needs | Cloud et al. 2025, arXiv 2507.14805: "this effect only occurs when the teacher and student have the same (or behaviorally matched) base models" (the abstracts, not the full paper, were read) | Condition stated too broadly |

## Minor (probably not worth a note)

| Raw | Plan | Said | Correct | Evidence |
|---|---|---|---|---|
| 1:53:39-1:53:47 | 1:18:31 | "the smallest **distance**, between the two least related texts, is 0.72" | That is cosine **similarity**; 0.72 is the smallest similarity. The same word is used loosely at 1:20:09. The point (unrelated texts still score high) holds | Slide 90: "cosine similarity between two different chunks", 0.72 to 0.95 |
| 1:21:24-1:21:37 | 50:04 | Context relevance explained per chunk ("was this chunk needed") | In the Ragas paper it is per sentence; per chunk is the library's context precision, which he names next | Slides 51-52 |

## Maybe ASR

| Raw | Plan | Caption | Slide |
|---|---|---|---|
| 1:00:05-1:00:15 | 36:23 | "4762", then "4 31 ... 4 73" | 4.631 / 4.762 = 0.973. Both numbers were read right a few seconds earlier |
| 1:01:14-1:01:19 | 37:17 | "recall at zero ... has its own name, hit rate" | recall@1. He corrects the statement himself on camera right after |

## Checked and correct

- Cold open: retrieval scores near perfect, the answer built on the 2019 revision is wrong (slides 2-4).
- recall@5 = 2/3 = 0.67 on the three questions; recall@k never falls as k grows (slides 30-31).
- MRR as the mean of 1/rank for ranks 1, 2, 10 (slide 32).
- nDCG: DCG 4.631, ideal 4.762, always up to 1; the log discount he skipped he named as skipped (slides 36-37).
- hit rate@1 = recall@1 with one relevant chunk per question; R-precision as precision at rank R (slide 40).
- Ragas: 2023 paper, 2024 publication, gpt-3.5-turbo and ada-002; faithfulness 3/4; 3 questions written back by default; 0.957 vs 0.845 (slides 42-49).
- WikiEval: 50 questions from Wikipedia, human pairs, agreement checked first between the two people (slide 56).
- Judge advice: yes/no over a 10-point score, compare only, freeze the judge, the three biases (slide 58).
- HyDE, the PRS-220 -> PRS-400 two-step question, graph RAG, "400 incidents, top 50" as a counting question (slides 76-85).
- Anisotropy, the narrow cone, 0.72 as the lowest pair (slides 90-91).
- Emergent misalignment: a model tuned on insecure code praised Nazis (Betley et al. 2025; from memory, not looked up).
- Distillation claims against DeepSeek, Moonshot (Kimi) and MiniMax (Anthropic, 23 Feb 2026) and Alibaba's Qwen lab (June 2026); these are Anthropic's own allegations.
