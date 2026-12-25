---
name: youtube-timestamps
description: Fetch YouTube subtitles via yt-dlp and propose chapter timestamps (YouTube-style chapters / table of contents), a short abstract, hashtags, and a handful of title suggestions for a given video URL, then assemble the description + timestamps + hashtags into one paste-ready file. Use this whenever the user wants to generate timestamps, chapters, a table of contents, section markers, a summary/abstract, hashtags, or video title ideas for a YouTube video, even if they only paste a URL without explicitly saying "timestamps". Handles auto-generated subtitles in any language (default Armenian / hy). Five explicit workflows: fetch subtitles, generate timestamps from the transcript, verify the proposed timestamps, write an abstract, and assemble a combined YouTube description (abstract + timestamps + hashtags) alongside a small set of suggested video titles. A final stage reviews the lecture for the speaker's own mistakes and, only after the user confirms, adds the corrections to the description above the chapters.
---

# YouTube Timestamp Generator

Generate YouTube-style chapter timestamps, a short abstract, and hashtags for a video by fetching its (auto-generated) subtitles and reasoning about content structure, then assemble everything into one paste-ready description. Built for Armenian (`hy`) by default, works for any language yt-dlp can pull.

**If the video is an unedited recording, run the `lecture-edit-points` skill first.** Chapters come after the user saves the cuts in Studio, because every cut shifts the times after it.

The workflow is split into **five explicit stages, plus a final correctness review**. Run them in order — do not try to do everything in one shot. Each stage's output is the next stage's input, and the user can inspect/edit between stages.

```
fetch  ->  generate  ->  verify  ->  abstract  ->  assemble                                  ->  review
(yt-dlp)   (LLM)         (script)    (LLM)        (LLM: + hashtags -> description.txt)          (LLM: lecture mistakes ->
                                                                                                  confirm -> description)
```

## Working directory

The fetch script (stage 1) creates the per-video working directory itself and prints its path as `output_dir`. The folder name is `<YYYY-MM-DD>_<latin-slug>_<video-id>` (today's date + the title transliterated from Armenian to Latin and slugified + the video id), e.g. `output/2026-05-23_Das-50-Informaciayi-tesutyun_MxakqkjXtQY/`. Read `output_dir` from the stage-1 JSON and use it for every later stage — don't hardcode a path. Keeping the date + a readable slug in the name makes runs easy to find later; the id keeps them unique.

```
output/<YYYY-MM-DD>_<latin-slug>_<video-id>/
├── <video-id>.hy.vtt      # raw subtitles from yt-dlp
├── transcript.txt         # cleaned, deduplicated transcript with timestamps
├── metadata.json          # id, title, duration, uploader, url
├── timestamps.txt         # proposed chapters (stage 2) — verifier input, intermediate
├── verify_report.json     # output of stage 3
├── abstract.txt           # short abstract (stage 4) — intermediate
├── description.txt        # FINAL deliverable #1: abstract + timestamps + hashtags (stage 5)
├── titles.txt             # FINAL deliverable #2: 3-5 suggested YouTube titles (stage 5)
├── review.md              # stage 6: the lecturer's mistakes found, with evidence
├── corrections.txt        # stage 6: approved corrections, go into the description
└── logs/fetch_subtitles.log
```

The finished `description.txt` is **also copied** (stage 5) into a shared, flat
`final/` folder at the repo root, renamed by lesson number to match the thumbnail
naming (`final/ML<NN>.txt`, e.g. `final/ML11.txt`). This gives one place to grab
every paste-ready description without digging through per-video folders.

---

## Stage 1: Fetch subtitles

```bash
python .claude/skills/youtube-timestamps/scripts/fetch_subtitles.py \
    <youtube-url> \
    --lang hy
```

The script picks the output directory itself (`<output-base>/<date>_<slug>_<id>`, default base `output`) and prints it as `output_dir` in the JSON. Grab that path and reuse it for stages 2-5. To force an exact path, pass `--output-dir <path>`.

### Private / unlisted / age-gated videos

If yt-dlp fails with `Private video. Sign in if you've been granted access`, rerun with `--cookies-from-browser`:

```bash
python .claude/skills/youtube-timestamps/scripts/fetch_subtitles.py \
    <youtube-url> --lang hy \
    --cookies-from-browser chrome
```

Use the browser the user is actually signed into YouTube with: `chrome`, `firefox`, `edge`, or `brave`. No file handling — it reads the live browser session.

### Language fallback

If `hy` auto-subs are not available, the script fails loudly (no `.vtt` produced). List available subs with `yt-dlp --list-subs <url>` and ask the user which to use.

### What it outputs (JSON on stdout)

- `output_dir` — the auto-named working directory; reuse it for stages 2-5
- `vtt` — raw subtitle file path
- `transcript` — cleaned transcript path (this is what stage 2 reads)
- `metadata` — metadata JSON path
- `duration_seconds`, `title`, `transcript_lines` — convenience fields

### How the VTT cleaner works

YouTube auto-generated VTT uses a two-line scrolling window:

- "Real" cues contain per-word timing tags (`<00:00:01.000><c>word</c>`) and two text lines: the previous settled line on top, the new line being spoken on the bottom.
- Between them are 10-millisecond "placeholder" cues containing only the just-settled line, with no timing tags.

The cleaner keeps only cues that contain `<c>` tags (the real ones), takes the **last** text line of each (the new content), strips the timing tags, and de-duplicates consecutive identical lines. For non-auto manual subtitles (no `<c>` tags anywhere), it falls back to a simple prefix-dedup pass.

Result: one `MM:SS  text` (or `H:MM:SS  text` for >1hr videos) per settled segment.

---

## Stage 2: Generate timestamps

This stage is **your reasoning**, not a script. Read `transcript.txt` and `metadata.json`, then propose a YouTube-format chapter list.

### Output format

Write proposed chapters to `<output-dir>/timestamps.txt`, one per line:

```
0:00 <Label>
2:34 <Label>
7:15 <Label>
```

Or for videos >1hr (use `H:MM:SS` for **every** chapter, including `0:00:00` — never mix formats):

```
0:00:00 <Label>
0:12:34 <Label>
1:07:15 <Label>
```

Use the same language as the transcript for labels. 2-7 words. Descriptive, not generic — "Intro" / "Outro" are OK only when nothing more specific fits.

### Nesting: indent sub-chapters with 4 spaces

When a parent topic needs several chapters of its own, indent the children by
putting **exactly 4 spaces before the timestamp**:

```
20:12 Ոնց ընտրենք k-ն՝ արմունկի մեթոդ
    21:02 Ինչու ա silhouette-ը էստեղ տանջվում
    24:43 Կանգնում ենք 16 գույնի վրա
25:39 Ֆայլի չափը՝ տեսականորեն
    29:38 PNG՝ 76 անգամից մինչև 10 անգամ
    30:29 JPEG-ը ավելի վատ ա ճզմում
```

This is **verified against the live API**, not inferred from blog posts: pushed to
lesson 35 (`WT9-8Ly0EvI`, 2026-08-31) with 18 of 33 chapters indented, YouTube
parsed all 33 chapters and kept the indentation in the description. What the test
established:

- **Indentation before the timestamp does NOT break chapters.** A lot of writing
  online claims any stray character before a timestamp invalidates the whole list.
  That is wrong for leading whitespace — the chapters parsed fine. Don't "fix" this
  back to a flat list on the strength of a blog post; re-run the test instead.
- **Tabs get collapsed to one space; literal spaces are preserved.** A `	` indent
  came back from the API as `' '` (one space), which is too faint to read as
  hierarchy. Four spaces came back as `'    '`, intact. So use spaces, never tabs.
- **The chapter title stays clean.** Because the indent sits before the timestamp,
  it is not part of the title YouTube shows on the progress bar — which is why this
  beats prefixing the label with a marker like `↳`, where the marker would show up
  inside every sub-chapter's title in the player.

Rules:

- **One level only.** YouTube chapters are a flat list; the hierarchy is purely
  visual in the description. Don't indent 8 spaces for grandchildren — promote the
  sub-topic to a parent instead.
- **A parent needs at least two children.** A lone indented chapter is just a
  chapter; either fold it into the parent or leave both flat.
- **Nest only where the structure is real.** A lecture hopping across 20 unrelated
  topics stays flat. Practicals and multi-algorithm lectures are where it earns its
  keep (ML32: K-means → its variants; ML35: file size → PNG, JPEG, the surprise).
- The minimum-gap rule applies to parents and children alike — an indented chapter
  is still a chapter, so it still needs its 30s.
- Write the indentation into `timestamps.txt` itself, so what the verifier checks is
  what gets published. The verifier ignores the leading spaces.

### Cleaning ASR garbage in labels

Armenian auto-subs frequently produce mid-word script splices like `Pվ value հեcking` (p-value hacking with Latin/Armenian fragments mashed together) or `survivor բesին` (survivor bias). Do **not** copy these verbatim into labels. For each technical term that appears garbled:

1. Decide whether the term has a standard Armenian translation. **Check the bundled glossary first**: `.claude/skills/youtube-timestamps/assets/glossary.csv` is a curated English→Armenian math/stats translation table (~1060 entries). Grep case-insensitively and fuzzily — the file uses LaTeX-style markup for some entries (e.g. `$p$-value` rather than `p-value`):
   ```bash
   grep -i "p.value\|null hyp\|variance\|regression" .claude/skills/youtube-timestamps/assets/glossary.csv
   # $p$-value,$p$-արժեք,
   # null hypothesis,զրոյական վարկած,
   # variance,"դիսպերսիա, վարիացիա",
   # linear regression,գծային ռեգրեսիա,
   ```
2. If the glossary has it, use the Armenian translation in the label (strip any `$...$` LaTeX from the term you write — that's source markup, not the term itself).
3. If the glossary doesn't have it (e.g. `p-hacking`, `survivorship bias`, `Goodhart's law`), use the clean English term — that's how the lecturer code-switches anyway, and a clean English term is better than a garbled half-Armenian one.

The glossary covers most core math/stats vocabulary (`null hypothesis → զրոյական վարկած`, `variance → դիսպերսիա, վարիացիա`, `confidence interval → վստահության միջակայք`, etc.). Worth scanning before you commit to an English term.

### Rules YouTube enforces (the verifier will check these)

1. **First chapter must be `0:00`** (or `0:00:00` for >1hr videos). No exceptions.
2. **At least 3 chapters total**.
3. **Minimum 10 seconds between chapters**. In practice aim for 30s+ — anything closer feels noisy.
4. **Strictly increasing timestamps**.
5. **All timestamps within video duration** (read `duration_seconds` from metadata).

### How to pick chapter boundaries

Auto-generated subtitles have no punctuation and no paragraphs, so you have to infer structure from content. Look for:

- **Topic shifts**: the speaker pivots to a new subject. In Armenian, listen for cue phrases like "լավ գանք X-ին" ("OK let's get to X"), "հիմա մի հատ ուրիշ X" ("now another X"), "անցնենք X-ի թեմային" ("let's move to the X topic"), "վերջին էֆեկտը..." ("the last effect is...").
- **Question/answer boundaries** in interviews.
- **Lists or enumerated sections** ("first... second... third...").

The right boundary is the line where the speaker **names** the new topic, not the wrap-up line of the previous one. If unsure, prefer landing 0-3s after a transition phrase rather than before — viewers expect to hear the topic name when they click.

### How many chapters?

Depends on content density, not duration. Guidelines:

- **Talks with clear sections** (e.g. a tutorial with 4 phases): 4-8 chapters, matching the actual sections.
- **Enumerative content** (e.g. "50 statistical tricks", "10 tips for X"): scale up. Group related items into named clusters of 2-5 items each. A 90-minute lecture with 50 named items can legitimately need 15-20 chapters.
- **Conversational / no clear structure**: 5-10 chapters at roughly even spacing, marking the topics that actually came up.

There is no hard cap, but more than ~20 chapters in a single video is rare and usually means you should consolidate. The skill's verifier doesn't enforce a maximum — judgment call.

Nesting (see above) raises that ceiling: a 33-chapter list that groups into 15 parents with indented children scans far better than 20 flat ones, because the reader's eye lands on the parents first. So when a long lecture genuinely has that structure, prefer nesting it over merging chapters down to hit an arbitrary count.

### Honesty about uncertainty

Auto-generated Armenian subs are noisy. If you can't make out the content of a section, say so to the user instead of inventing a confident-sounding label. It's better to flag "between 8:00 and 11:00 the subs are too garbled to summarize confidently" than to write a wrong label.

---

## Stage 3: Verify

```bash
python .claude/skills/youtube-timestamps/scripts/verify_timestamps.py \
    <output-dir>/timestamps.txt \
    --metadata <output-dir>/metadata.json \
    --transcript <output-dir>/transcript.txt \
    --min-gap 30
```

### Structural checks (default)

- Every line parses as `M:SS Label` or `H:MM:SS Label`.
- First timestamp is exactly `0:00` (or `0:00:00`).
- Timestamps strictly increase.
- Gap between consecutive chapters >= `--min-gap` (default 30; YouTube's hard floor is 10).
- No timestamp past video duration.
- Per-chapter context: prints the nearest transcript lines (±15s) so you can spot a mismatched label.

Writes `verify_report.json` and prints it to stdout. Exit code 0 if valid, 1 otherwise.

### Boundary precision audit (optional)

Add `--audit-boundaries` to also get a ±10s window around each chapter, with each line marked `>>>` (at or after the boundary) or blank (before):

```bash
python .claude/skills/youtube-timestamps/scripts/verify_timestamps.py \
    <output-dir>/timestamps.txt \
    --metadata <output-dir>/metadata.json \
    --transcript <output-dir>/transcript.txt \
    --audit-boundaries
```

Use this to confirm the topic transition actually happens **at** the chapter stamp, not 5-10s before or after. If you see the topic-naming sentence sitting in the "before" block, the boundary is late; tighten it.

### Glossary cross-check (required before anything is published)

Run it on every file that will reach YouTube: the chapters, the titles, the assembled description
and any chapter comment.

```bash
python .claude/skills/youtube-timestamps/scripts/glossary_check.py \
    <output-dir>/timestamps.txt <output-dir>/titles.txt <output-dir>/description.txt
```

It reports three kinds of finding (details in the script's docstring):
- `DENY`: a term from `assets/glossary_denylist.csv`, i.e. a word the user has already corrected
  (`չօրինակ` -> `հակաօրինակ`, `վայրեջք` -> `վայրէջք`, ...). Exit code 1. **Fix every one.**
- `NEAR`: a word one letter off a glossary term (`կոմումատիվ` for `կոմուտատիվ`). Usually a typo;
  some are ordinary words that happen to be close (`սպասում`, `ներսում`), so judge each.
- `ENG`: an English glossary term with none of its Armenian forms on the line. Use the glossary's
  Armenian term unless the series deliberately keeps English (the ML course does).

**When the user corrects a term, add it to `assets/glossary_denylist.csv`** (wrong, right, why) in the
same step, so the next run catches it everywhere. To re-check everything already published on both
channels: `python scripts/non_essential/glossary_scan_channels.py` (~100 s, read-only, writes
`output/glossary_scan/scan.json`).

The checker sees words, not mathematics: it passed `gcd(f, Df)=1` (should be `≠ 1`) and
`ℤ[i]` for `ℤ[x]`. Also **read every label once as a reader would**, checking each formula and
hypothesis; the 2026-10-22 cross-check of Papikian found 6 such slips that no word check could
(learning `2026-10-22-2052_counterexample-is-hakaorinak-not-chorinak.md`).

### What to do on failure

If verification fails or a spot-check looks wrong, **go back to stage 2 and revise**. Don't silently "fix" timestamps without re-checking against the transcript — the whole point of separate stages is that each one is auditable.

---

## Stage 4: Abstract

Write a short abstract of the video to `<output-dir>/abstract.txt`. Keep it tight (3-5 sentences). Tone should match the lecturer's register — for casual Armenian lectures, write casual Armenian ("Սովորում ենք, թե ոնց...") rather than stiff academic prose. The goal is: someone scanning the abstract should know whether to watch the video.

Cover:
1. What the video is (lesson number / series context, if any).
2. What gets taught or shown (key terms, named methods, main thread).
3. Optionally: 2-3 concrete examples the speaker uses, since these are usually what makes the abstract recognizable to people who've seen the video.

Same glossary rule as stage 2: when introducing an English technical term in the abstract, check `assets/glossary.csv` first. Prefer the Armenian form if one exists.

---

## Stage 5: Assemble combined description (+ hashtags)

This stage produces the **final deliverable**: one paste-ready `<output-dir>/description.txt`. It opens with the **chosen video title** on the very first line (so the user copies title + description from a single file — see below), then a divider, then the channel template that stacks the abstract, the timestamps, and a hashtag line — in that order, because that is the order a YouTube description wants them (summary up top, chapters in the middle so YouTube parses them into clickable chapters, hashtags at the very bottom).

### Generate hashtags

Pick **8-12 hashtags**, mixing Armenian and English (Armenian topic tags for the channel's audience plus the English technical terms people actually search). Rules that matter:

- Hashtags cannot contain spaces — concatenate multi-word terms (`#machinelearning`, `#ինֆորմացիայիտեսություն`), don't insert hyphens or spaces.
- Put the 3 most important first: YouTube surfaces only the first 3 above the video title.
- Derive them from the actual content (the named methods/topics from stage 2) plus the series/channel. Don't pad with generic junk like `#video` or `#youtube`.
- Same glossary spirit as stage 2: a clean English term beats a garbled half-translation, but prefer the Armenian form when it's the natural one for the audience.

### Assemble the file

ALWAYS use this exact layout for `description.txt` (the user's actual channel template). **YouTube rejects descriptions that contain ASCII `<` or `>` anywhere — even as math operators between spaces, not just as paired tags**. So before writing the file: scan the timestamps and abstract for any ASCII `<` or `>` and swap them for Unicode lookalikes that render identically (or near-identically) but use different code points YouTube doesn't filter:

- `>` (U+003E ASCII GREATER-THAN — **rejected**) → `＞` (U+FF1E FULLWIDTH GREATER-THAN — **accepted**)
- `<` (U+003C ASCII LESS-THAN — **rejected**) → `＜` (U+FF1C FULLWIDTH LESS-THAN — **accepted**)
- `≥` and `≤` (U+2265, U+2264) are already single Unicode glyphs — keep them as-is.

Concrete examples:
- `p > n`  →  `p ＞ n`
- `n < p`  →  `n ＜ p`
- `0 < ε < 1`  →  `0 ＜ ε ＜ 1`

Same rule applies to placeholders: use `TODO: …` instead of `<...>`. Never emit any ASCII `<` or `>` in the description.

```
🎬 Վերնագիր՝ The chosen video title goes here

──────────────────────────────

🔗 Դասընթացին միանալու հղումը՝
https://t.me/metric_academy

📚 Նյութը՝
TODO: paste materials URL here

⏳ Թեմաներ՝ (Opus 5.5)
0:00 First chapter label
2:34 Second chapter label
...

📌 Նկարագիր (Opus 5.5)
The stage-4 abstract goes here.

#Hashtag1 #Hashtag2 ...
```

**Fixed elements that NEVER change:**
- The **title header on top**: the first line is `🎬 Վերնագիր՝ <chosen title>`, followed by a blank line, a divider line (`──────────────────────────────`), and a blank line, then the rest of the template. The user wants this so they can copy ONE file and set both the YouTube title and description from it. Use the title the user picked from `titles.txt` (or, running unattended, your top recommendation from that file). Put the title verbatim — pure Armenian if that is what was chosen; the channel suffix (`| Մեքենայական ուսուցում`) is optional, add it only if the chosen title already includes it.
  - **This header is local-only: it must never reach YouTube.** The title is its own YouTube field, and the user was deleting the header by hand in YouTube Studio after every API push (ML36-41). `scripts/yt_publish.py set-description` now strips it automatically before uploading (and raises if the top of the file starts with `🎬` but isn't in the `title / blank / divider / blank` layout), so push `final/ML<NN>.txt` as-is. If you ever publish a description by any other route, drop those first four lines yourself.
- The two emoji-header lines (`🔗 Դասընթացին միանալու հղումը՝` and `📚 Նյութը՝`) and the Telegram URL (`https://t.me/metric_academy`) are baked in. Always include them verbatim.
- The emoji headers above timestamps (`⏳ Թեմաներ՝`) and abstract (`📌 Նկարագիր`) are required.

**Per-lesson elements:**
- **Materials URL** — the GitHub Pages link to the lesson notes. **Resolve it automatically** from the course repo instead of leaving a placeholder: run
  ```bash
  python .claude/skills/youtube-timestamps/scripts/resolve_materials_url.py --lesson <NN>
  ```
  and paste the printed URL into the `📚 Նյութը՝` line. The published notes mirror the repo: a lecture's `<NN>_*.tex` lives in a section folder (e.g. `ml/03_classification/13_threshold_tuning.tex`), and that folder's chapter page is the materials link — so a whole section shares one page (lessons 11-16 → `.../ml/03_classification/03_classification.html`, lesson 17 → `.../ml/04_trees/04_trees.html`). Practicals have no own numbered `.tex`, so the script maps them to their chapter via the nearest lower-numbered lecture (lesson 16 → 03_classification). The course repo is a sibling of this project, NOT inside it: `C:\Users\hayk_\OneDrive\Desktop\01_python_math_ml_course` (it also holds datasets and class figures, useful for thumbnails). Only if the script fails loudly (unknown lesson, repo moved) fall back to the literal `TODO: paste materials URL here` (NO angle brackets — YouTube strips them) so the user spots it before posting. To backfill already-written descriptions, `resolve_materials_url.py --all` fills every `output/*/description.txt` whose materials line is still a TODO.
  - **Large Language Models series (from 2026-10-28):** its own numbering from `[01]`, titles end in `| Large Language Models`, own public playlist "Large Language Models" (`PLYwuWfnw6epU`). Materials: `resolve_materials_url.py --lesson NN --series llm` -> `llms/NN_*/<page>.html` (strict, no fallback; `--fill` detects the series from the title). Check the link loads: on 2026-10-28 the new `llms/` pages were 404 until the course site was rebuilt (the user's fix). The paste-ready copy is `final/LLMNN.txt`, written by hand: `finalize_description.py` names files by `[NN]` and would overwrite `final/ML01.txt`.
- **Model attribution** — the LLM that generated each section, in parentheses. The user wants honest attribution per section because timestamps and abstract may be generated by different models / different runs. Default to the model actually running the stage — as of 2026-09-26 that is `(Opus 5.5)` (from ML46 on; ML42-45 really were Opus 5, so their tags stay). Check which model you are before writing this line; do NOT copy the tag from an older lesson's description. If the same model generated both sections, put the same tag on both; if different, write each section's actual generator.

The abstract often opens with a casual greeting in the lecturer's voice — e.g. `Դե, բարի գալուստ :^)` for an intro lesson. Keep that opening if you wrote one in stage 4.

Keep the `timestamps.txt` and `abstract.txt` intermediates on disk (the verifier reads `timestamps.txt`); `description.txt` is what the user pastes into YouTube.

**YouTube caps a description at 5000 characters**, and `yt_publish.py set-description` refuses anything longer (after stripping the title header). Count before publishing: `LC_ALL=C.UTF-8 wc -m description.txt` (the header adds ~110). A normal lecture lands near 4200, but a long one with dense nested chapters overflows. When it does, cut in this order: fold minor sub-chapters into their parent (plumbing steps like "logging", "output layer", "the optimizer line"), shorten long labels, then trim the abstract back to 3-5 sentences. Re-run the verifier after cutting.

> Learned 2026-09-26: ML46 (1h40m practical) came out at 73 chapters and a ~1700-char abstract, 5788 chars in total, and the push failed. Dropping 7 plumbing sub-chapters, shortening labels and halving the abstract got it to 4450 with 66 chapters, all parsed by YouTube.

### Copy into the shared `final/` folder

After `description.txt` is written, copy it into the flat `final/` folder at the
repo root, renamed by lesson number so it matches the thumbnail (`final/ML<NN>.txt`).
This is the last step of stage 5 and gives the user one place to grab every
paste-ready description. Run:

```bash
python scripts/finalize_description.py --output-dir <output-dir>
```

The script reads the `[NN]` from the title on the first line of `description.txt`
and writes `final/ML<NN>.txt` (zero-padded, e.g. `[11]` → `final/ML11.txt`). It
fails loudly if the description is missing or has no `[NN]` number. (`--all`
backfills every `output/*/description.txt` at once.)

### Title suggestions

Always also write **3-5 candidate YouTube titles** to `<output-dir>/titles.txt`, one per line. The title is a separate YouTube field (not part of the description), so it lives in its own file — never paste it into `description.txt`.

Why this is required: lecturers often upload with a placeholder title (`ToDo`, `Untitled`, etc.) and forget to rename. Surfacing a few options every time makes it trivial to pick one.

How to pick them:

- **Match the channel's existing template.** The user's two active series each have their own naming pattern:
  - **Մաթեմատիկա ML-ի համար** (math-for-ML series): `Դաս NN | <topic> | Մաթեմատիկա ML-ի համար`
  - **Մեքենայական ուսուցում** (ML series, newer): `[NN] <topic> | Մեքենայական ուսուցում`
  Look at the current title in `metadata.json` (and surrounding context — does the lesson talk about ML practice or math foundations?) to decide which template to use. Pattern consistency is what makes a suggestion feel like a real candidate rather than a generic rewrite. Keep the lesson number and series suffix; vary the middle `<topic>` segment.
- **Cover a few angles.** A literal/descriptive one (what topics are covered), a hook-oriented one (the most surprising or memorable thread, e.g. the Gaussian/CLT connection), and a search-friendly one with the recognizable English ML terms (KL, MLE, Mutual Information, etc.).
- **Stay under ~70 characters** in the visible portion. YouTube's hard limit is 100; longer titles get truncated in search results and on mobile.
- Same glossary rule as stage 2: prefer the Armenian form when one exists, but keep English for terms readers actually search for (KL, MLE, Cross Entropy, Mutual Information).

Example for ML 01 (Linear Regression intro) using the new ML-series template — this is what the user actually shipped:
`[01] Մեքենայական ուսուցման ներածություն. Գծային ռեգրեսիա | Մեքենայական ուսուցում`

If the existing title is already good (a real, content-describing title — not a placeholder), say so explicitly in the wrap-up; still write `titles.txt`, but flag that the current title is fine to keep.

---

## Stage 6: Correctness review (+ corrections in the description, only on confirmation)

**Only for the user's own videos (Metric Academy channel).** Lectures on the Համալսարանական
մաթեմատիկա (umath) channel are given by other lecturers and get no correction notes at all
(DECISIONS.md #25, 2026-10-23). There, a slip found while checking chapters only shapes the label
(state the correct condition), it never becomes a `⚠️ Ուղղումներ՝` block.

The last stage, after everything is published: read the lecture as a reviewer
and find what the lecturer (the user) **got wrong**, so the corrections
can go into the description (until 2026-10-03: a comment under the video). Added 2026-10-01 at the user's request, after the ML47
review found two reversed percentages and a wrong claim about a checkpoint.

### 1. Hunt

Go through the transcript looking for:
- **Numbers that disagree with the lesson's sources.** For a practical, the
  solution notebook's printed outputs (`ml/<NN>_*/<NN>_*.ipynb`); for a lecture,
  the slide deck / notes. Extract the outputs and compare: counts, percentages,
  parameter counts, losses, shapes.
- **Reversed statements**: "X% did not happen" when X% did; "A of B" when it is
  B of A. These are the most common slip and the most misleading.
- **Self-contradictions** within the lecture (39 in one place, 40 in another).
- **Claims about what the code does** that the code does not do (e.g. what a
  checkpoint contains) - check the notebook source, not memory.
- **Formula slips**, wrong definitions, wrong dates or attributions.
- **News and fast-changing facts** (acquisitions, renames, prices, model
  versions): verify each with a web search, and cite it.
- **Framing that the lesson's own results contradict** (calling an approach
  worse when the comparison table shows it won).

### 2. Separate what is certain from what is the captions

Auto-captions garble numbers. For each finding decide:
- **Clear mistake** - the transcript is unambiguous and the source disagrees.
- **Maybe ASR** - the caption could be the recognizer, not the speaker (e.g.
  "205000" for a correct "20,500"). These never go into the corrections unless the
  user confirms they said it.
- **Framing** - not wrong, but misleading given the results.
Also note what was checked and **correct**, briefly; it tells the user the
review was real and not a fishing trip.

### 3. Write it down

- `<output-dir>/review.md`: one row per finding - timestamp, what was said,
  what is correct, the evidence (notebook cell output, slide, URL), category.
- `<output-dir>/corrections.txt`: the draft corrections, in **Armenian, first
  person** (the lecturer speaking). One line per clear mistake, starting with a
  **`- ` bullet and the minute in words**, `- N-րդ րոպեին - ...` (rounded to the nearest
  minute), **never a `H:MM:SS` timestamp** (the user asked for minutes on ML48 and for the
  bullet on ML50, 2026-10-15: long lines run together without it). Plain hyphens, no ASCII
  `<` `>`. Clear mistakes only by default; framing items and news corrections only if
  they matter to a viewer.

### 4. Show, then STOP

Present the findings (the review table, grouped by category) and the draft
corrections to the user, and **wait**. Do not publish anything on a general "ok" to
something else - the user confirms the corrections themselves, and may drop or reword
items (on ML48 they kept 3 of 5). Edit `corrections.txt` to match what they approve.

If nothing is wrong, say so plainly and add nothing.

### 5. Publish (only after explicit confirmation)

The corrections go **in the description, above the chapters** (DECISIONS.md #4):

```
⚠️ Ուղղումներ՝ (Opus 5.5)
- 15-րդ րոպեին - ...
- 73-րդ րոպեին - ...

⏳ Թեմաներ՝ (Opus 5.5)
0:00:00 ...
```

Insert the block into `description.txt`, rerun `finalize_description.py`, push with
`set-description`, check the 5,000-char count, and confirm YouTube still parses every
chapter (`yt-dlp --skip-download --print "%(chapters)j" <url>`).

**A comment is posted only if the user asks for one** (it was the default before
2026-10-03, see #1). In that case write the comment text to
`<output-dir>/correction_comment.txt` and run:

```bash
python scripts/yt_publish.py add-comment <VIDEO_ID> <output-dir>/correction_comment.txt
```

It refuses to post a duplicate of a comment already on the video (the tool has
no delete, so a re-run must not double-post). **The YouTube Data API cannot pin
comments** - tell the user to pin it in YouTube Studio if they want it on top.
A posted comment can only be deleted by hand in Studio, but its text can be replaced in place:
`python scripts/yt_publish.py update-comment <COMMENT_ID> <file>` (the id is printed by
`add-comment`; YouTube marks the comment "(edited)"). It only edits the channel's own comments
and is a no-op when the text is already identical.

---

## Defaults and conventions

- **Language**: default `hy`. Override with `--lang` on fetch.
- **Output dir**: auto-named `<output-base>/<date>_<latin-slug>_<id>` by the fetch script (default base `output`). Override the base with `--output-base`, or the whole path with `--output-dir`. The Armenian→Latin slug map lives in `scripts/fetch_subtitles.py` (`ARM_TO_LAT`).
- **Min gap**: default 30s on verifier. Use `--min-gap 10` for denser chapters.
- **Auth**: `--cookies-from-browser <browser>` on fetch for private/unlisted videos.
- **Logging**: `logs/fetch_subtitles.log` inside the working dir, plus stderr.
- **Encoding**: everything UTF-8. Scripts force `sys.stdout.reconfigure(encoding="utf-8")` because Windows defaults to cp1252 which mangles non-Latin scripts.
- **Glossary**: `assets/glossary.csv` — ~1060 English→Armenian math/stats term mappings. Consult before deciding whether to use an English or Armenian technical term in labels/abstract. **The original rows are the ground truth** (the user, 2026-10-23: "whatever is there is correct"): never edit them. Our own term picks go only in the `# ADDITIONS` section at the end, one row each, with "added <date> (the user's pick)" in the third column.

## When you're done

Before presenting, run `scripts/finalize_description.py --output-dir <output-dir>` so the paste-ready description also lands in `final/ML<NN>.txt`.

Present to the user:
1. The full `description.txt` content (as one code block, ready to paste into YouTube) — abstract, then timestamps, then hashtags.
2. The 3-5 `titles.txt` candidates (as a separate code block). If the existing video title is already a real, content-describing one, say so and recommend keeping it; otherwise highlight which of the suggestions you'd pick and why.
3. A 1-2 sentence note on how you chose chapter boundaries and which terms you translated via glossary vs. kept in English.
4. Any uncertainty flags from stage 2.
5. The verifier's `issues` list if non-empty.
6. Confirm the copy landed in `final/ML<NN>.txt`.
7. The stage-6 correctness review and the draft corrections - and ask whether to
   add them to the description. Never publish them in the same breath as presenting them.

## Last step: the line for the students' Telegram group

Once the title and description are live and the chapters are checked on the new captions, end with one line per
video in a code block (asked for on ML50/ML51, 2026-10-15) **and send the same line to the user's Telegram Saved
Messages**, so they can forward it to the students' group from the phone (the user, LLM [11], 2026-12-25):

```bash
python ~/OneDrive/Desktop/00_notes/.claude/skills/telegram-saved-messages/scripts/send_to_saved.py --text "<the line>"
```

- One message per video, without asking: this is a standing step. The script can reach Saved Messages only (00_notes
  DECISIONS #82, #96); never post to the group itself. Say in the reply that it was sent.
- Send it even while the video is still unlisted, and say so: the user makes it public and forwards the line then.
- If the send fails, show the error and put the line on the clipboard instead.

The line's format:

```
Lecture [50] Transfer Learning & Grad-CAM (36 min) - https://youtu.be/yBi1pbk4j2M
Project [52] CNN: Playing Zmeyka (76 min) - https://youtu.be/q8JM6nR03-Q
```

- **First word:** `Lecture` for a lecture, `Project` for a practical (Գործնական), the same call
  as the thumbnail's practical pill (`"practical": True` in its LESSONS entry). Learned
  2026-10-17: I wrote "Lecture [52]" for the snake practical; the user: "this was not a lecture
  this is practical ... actually saying project would have been even better".
- **Title:** the published title without the series suffix (`| Մեքենայական ուսուցում`).
- **Minutes:** the published video's length (`duration` in the fetched `metadata.json`; for an
  edited video, the one in `edited/`), rounded to the nearest minute.
- **URL:** `https://youtu.be/<ID>`. Nothing else goes in the block.
