# Edit-point preferences, learned from the user's ML48 Studio adjustments

I entered 24 cuts in YouTube Studio for ML48 (3 s silence threshold plus my
content cuts). The user then moved cuts by hand and said they like the result.
They kept all 24 cuts and every one of my silence-only cuts. Every change made a
cut longer, in a few repeatable ways. Total removed: mine 15.2 min, theirs
17.1 min (+114 s); new length 1:28:47. The final list is in
`output/2026-10-03_48-cnn-operation-Meqenayakan-usucum_pWrFBaTtD9s/studio_final_cuts.json`.

**Rules for the content-cut stage (`content_cuts.json`):**

1. **Cut the prompt itself, not only the silence after it.** "Any questions?",
   "OK so far, people?", "think carefully, ask now if unclear" all go.
   - Cut 5 start -3.2 s and Cut 3 start -2.3 s.
   - Cut 2 start -8.5 s, which also took the "I'll send it in the chat" tail.
   - **If a student then asks, cut right up to the student's first word and keep the
     question.** Cut 7 grew from 8 s to 33 s (0:42:51.8 to 0:43:24.8): the
     prompt and its silences went, the question stayed.
2. **Thinking aloud while answering is cut in full**, up to where the clean
   explanation restarts: "wait, wait, let me think so I don't say something
   wrong", mumbling, half-sentences.
   - Cuts 10-13 became one 65 s stretch, 1:01:01.2 to 1:02:06.4.
   - My judgment cut there (1:01:28-1:01:51) was unticked by default. That was too
     timid: default these to cut.
3. **Swallow short non-content sounds at or between cut edges** instead of
   stopping the cut at them:
   - "but OK" (Cut 2 end +2 s) and "yes" (Cut 18 end +1.6 s);
   - the tail of a false restart (Cut 8 end +3 s);
   - a trailing-off sentence end, "...or post-" (Cut 17 start -4 s);
   - a 1.5 s filler between two silences (Cuts 19 and 20 joined).
   - Rule of thumb: a non-content sound under about 2 s next to a cut belongs inside the cut.
4. **Start on the first content sentence, end on the last one.**
   - Cut 1 end +4.5 s (to 0:08:21.2) dropped a lead-in before "we just finished neural nets".
   - Cut 24 start -9.8 s (to 1:42:59.6) dropped "oops" and "that's all I had planned for today".
   - The video now ends on the last explanation sentence.
5. **Unchanged:** all 9 cuts that were pure silence with no talk next to them
   (Cuts 4, 6, 9, 14, 15, 16, 21, 22, 23). The 0.35 s pause kept on each side and
   the 3 s minimum silence are right as they are.

**How this was measured:** I read the trim markers from the Studio editor page
(read only, before Save) and diffed them against my list frame by frame.
Positive d_end or negative d_start means the user cut more.

## ML49 (2026-10-04): same direction, plus pauses inside a demo

From 16 entered cuts to 17: +25.6 s removed, final length 1:10:07. File:
`output/2026-10-04_49-cnn-archit-Meqenayakan-usucum_OojZjVYzMiM/studio_final_cuts.json`.

- **Short sounds next to a cut get swallowed again (rule 3):**
  - Cut 2 and Cut 3 were joined into 0:14:27.7-0:14:46.8. That removed 4 s of uncaptioned
    speech between them and the "Դե" before the lecture starts.
  - Cut 13's end moved +2.6 s, to 1:22:20.2.
  - Cut 14 widened from 4.0 s to 12.0 s (1:23:53.7-1:24:05.7).
- **Pauses inside a live demo are cut too.** I had suggested keeping the two 3 s pauses in
  the snake demo, because viewers watch the screen there. The user added one cut over both,
  1:27:49.0-1:27:57.0. The screen activity doesn't save a pause.
- **A misread to avoid:** the user answered "lets keep the snake demo" to my suggestion to
  untick those pauses. I read it as "keep the demo uncut" and removed the cuts. They meant
  the opposite. Restate verbal changes as concrete cut times before rebuilding.

## ML50 (2026-10-14): edited on studio.html, same direction

From my 12 cuts to 15 (6 changed, 3 new), 0:36:47 -> 0:36:24 (+23 s removed). File:
`output/2026-10-14_50-transfer-ggradcam-Meqenayakan_yBi1pbk4j2M/studio_cuts_edited.txt`.

- **Fumbles start earlier than the captions show.** My "forgot the term" cut began at
  0:22:52; the user started it at 0:22:43, where the captions only had garble ("կարո ենք
  բանդուն", "վայ մոդունդ"), and split it to keep 0:23:05.6-0:23:10.3 (probably the term itself).
  Garbled captions right before a fumble are part of the fumble.
- **Thanks exchanges after a student question go** (new cut 0:19:12.7-0:19:15.9, "OK OK
  thanks" / "thank you"): rule 3 applies to the closing of an answer too.
- **A mumbled transition goes in full:** 0:37:41-0:38:10 ("we'll try fine-tuning on ResNet,
  the future models... we'll talk") became a new 3.7 s cut plus a cut widened from 6 s to 16 s.
- Three cut ends moved 0.04-0.9 s later: trailing bits get swallowed (rule 3 again).

## ML51 (2026-10-14): where the user kept more

From my 21 cuts to 23 (5 changed, 2 new). File:
`output/2026-10-14_51-vision-tasks-Meqenayakan-usucum_bPYSyraccrE/studio_cuts_edited.txt`.

- **A candid remark about the course stays; only the prompt goes.** My judgment cut
  1:35:07-1:35:56 ("honestly I'm a bit tired of these topics... I want us to get back to
  current topics, but if questions remain, welcome") became 1:35:43.6-1:35:56.5: the remark
  is kept, only "people" and the silence after it are cut.
- **The last content sentence is kept whole:** the outro cut moved from 1:42:14.7 to
  1:42:16.2, keeping all of "let me not dig into the term".
- **Two tiny new cuts (1.8-1.9 s)** mid-explanation, at 1:02:46.6 and 1:07:21.4.
- **The user cut the 1:23:22 mumble on their own** ("...uh, but yes, that's nothing"),
  while I was adding the same cut from the ML50 learning, a sign the rule is right.
- **Asked whether to add two thanks-exchange cuts at 1:40** (my reassurance to a student,
  "a very natural, pragmatic question", and the student's "thanks"), they declined - but only
  because they didn't want to check the list again: "i declined extra thanks just becuase didnt
  want to check again, that was a one time thing". The ML50 "thanks exchanges go" rule stands;
  put such cuts in the plan before the user reviews, not after. (I first wrote this down as a
  preference against the rule; that was a misread.)
- **Process lesson:** they reviewed the page I had built before adding three cuts (they
  hadn't reloaded), so the pasted list's "was" times matched the old plan. Check every
  pasted list against the plan it came from, and after a rebuild say plainly that an open
  tab is out of date.
- **End frame, both videos:** the page said 1:50:10:06, Studio's End trim marker was :07.
  Enter the last cut to Studio's marker (as on ML49).

## ML52 (2026-10-16): a practical - the on-screen fumbles stay

From my 48 Studio cuts to 41 entered (1:39:00 -> 1:16:26, 22.6 min removed; mine was 24.2).
The user's list had 49 cuts (20 changed, 1 new); 5 of them were shrunk to under 0.5 s and 3
pairs touched or overlapped by a frame. Files: `output/2026-10-16_52-Meqenayakan-usucum_q8JM6nR03-Q/`
`studio_cuts_edited.txt` (their paste) and `studio_cuts_to_enter.txt` (what went into Studio).

- **Kept, against rules 5 and 6:** hunting the folder for an example (16:19-16:45), the false
  start "I can show the capture process now... OK no" (only the pause before it was cut), "if
  I'm not mistaken... I won't check now" (54:51), the cosine/normalization aside (56:08), a
  forgotten class name (1:08:42), looking for frames in the data folder (1:26:56), and one plain
  2.7 s pause (15:29). In a practical the screen is the content: the viewer watches the notebook
  while the file or the word is being found. On practicals, default these cuts to unticked;
  on lectures, rule 5 stands (ML48, ML49).
- **Cut, as planned:** every "questions?" prompt with its silence, the whole pre-lecture block
  (including a 9-min off-topic Q&A about a student's job), an inaudible exchange (49:02), the
  end-of-class scheduling. The closing course-plan announcement stayed (it was unticked).
- **The end of the live demo stayed:** my cut started at 1:20:23 ("ah no, OK"); theirs at 1:20:41,
  "until you ask questions I'll just play".
- Six pause cuts got 1-2.5 s longer, and a new 2.4 s pause cut (rule 3 again).
- **Mechanics:** studio.html has no delete button, so the user shrinks a cut to nothing. Treat
  cuts under 0.5 s as dropped, merge cuts that overlap or leave at most one frame between them,
  and say both back before entering. Studio's End trim marker matched the list this time
  (1:38:59:15).

## ML53 (2026-10-21): a lecture reviewed on the timeline - the yellow 2 s pauses go

From my 28 cuts (13.1 min) to the user's 52 (14 changed, 24 new), 50 after merging two overlaps:
15.7 min removed, 1:17:42 -> 1:02:01. Files: `output/2026-10-21_53-rnn-Meqenayakan-usucum_p0EVWRZLtMI/`
`studio_cuts_edited.txt` (their paste) and `studio_cuts_to_enter.txt` (entered, diff identical).

- **Pauses under 3 s, where the timeline shows them in yellow (2 s+), mostly go.** Of the silences
  no planned cut touched (end-logistics block excluded):

  | silence | uncovered | cut by the user |
  |---|---|---|
  | 1.0-1.5 s | 111 | 8 (7%) |
  | 1.5-2.0 s | 44 | 7 (16%) |
  | 2.0-2.5 s | 16 | 10 (62%) |
  | 2.5-3.0 s | 3 | 1 (33%) |

  On ML48 (cards only, no timeline) the user kept the 3 s minimum. Open question for the user, not
  a rule yet: pre-tick 2-3 s pauses on lectures (`--min-silence 2`), or leave them to the review.
- **The end block went further than planned:** the unticked course-plan answer to a new student
  (1:10:12-1:12:31: fast lectures, then projects, portfolio, jobs) was cut too, so the whole
  1:08:24-1:14:45 stretch is one cut. Unlike ML52's closing course plan, this one answered a
  student's schedule question. The unticked homework suggestion stayed, and its start moved 25 s
  earlier to "homework-wise, Friday..." (1:14:45).
- **Kept on a lecture, against rule 5:** the homonym hunt at 44:34 ("which homonym can I give... I
  forgot all the Armenian ones at once"); only the "vay" and the pause after it went (44:44-44:50).
  A short, self-aware fumble that leads into the example can stay even on a lecture.
- **"That's all in principle" before a questions prompt goes with it** (1:06:05, cut 5 s earlier).
- Small edges again moved outward (34:31 cut +2.8 s over a garbled "yes, big").
- **The user asked me to press Save** ("once your done also quickly double check press save and
  acknowledge, i will be away"): `cut_list.py diff` identical, Studio's dialog said "Adjust video to
  new length: 1:02:01" (the prediction), tick "I acknowledge that these changes are permanent",
  "Confirm changes". Entry: dry run + 4 batches, 97/96/110/79 s.

## ML54 (2026-10-24): same direction, the unticked wrap-up goes too

From my 22 cuts (15.2 min) to the user's 33 (15 changed, 11 new), 31 after merging three
overlapping end cuts: 16.4 min removed, 55:43 -> 39:19.56. Files:
`output/2026-10-24_5x-x-Meqenayakan-usucum_m88ZdQhxHp8/studio_cuts_edited.txt` and `studio_cuts_to_enter.txt`.

- **The unticked closing wrap-up was cut again** ("congrats, another model family covered, LLMs
  slowly", 50:20): the video ends on the last plan item that matters to a viewer (the notebook
  that replaces the practical). Two lectures in a row now: an end-of-lecture course-plan or wrap-up
  block is better pre-ticked as a `judgment` cut.
- **The lead-in "Դե լավ, ժողովուրդ" before the first content sentence goes** (cut 1 +2.3 s).
- **A student's "I didn't picture this well" and my "let me try to explain better" went** (24:17-24:33):
  the re-explanation starts directly.
- **"I translated that badly" stayed** (46:53); only "but... yes" after it went. Same as ML51: a
  short candid remark stays, the filler around it goes.
- **All pre-ticked fumbles stayed cut**, including the 20 s Optimus Prime name hunt and the dropped
  example; the gate-sum thinking aloud (13:05) was widened by 1 s.
- 11 new cuts of 2-5 s, as on ML53 (the 3 s default stays, the user's choice on 2026-10-24).
- **Save dialog:** "Adjust video to new length: 39:19". `cut_list.py` had said 39:20 because it starts
  from YouTube's rounded 3343 s; from the frames (end marker 55:42:18 minus 24579 cut frames) it is
  39:19.56, and Studio truncates.

## LLM [01] Tokenization, uploaded as [55] (2026-10-28): the wrap-up stays this time

From my 28 cuts (27.1 min, incl. the 12.5-min break) to the user's 54 (14 changed, 30 new, 4 removed), 53
after merging: 27.5 min removed, 1:56:28 -> 1:28:57 (Studio's dialog). Files:
`output/2026-10-28_55-x-Meqenayakan-usucum_bhuxuKVhdSA/studio_cuts_edited.txt` and `studio_cuts_to_enter.txt`.

- **The closing "welcome to the LLM world" stayed**, unlike ML54's wrap-up: it opens a new block of
  the course, so it is content for a viewer, not logistics. Keep a first-lesson-of-a-block welcome;
  still pre-tick a routine end-of-lecture wrap-up.
- **The "Claude forgot the link" bit stayed**: a short, candid aside (ML51, ML54 again).
- **Two pauses waiting for students' answers in the BPE board example stayed**: the viewer gets the
  same moment to think. Don't pre-tick a pause that follows a question to the class when an answer
  comes after it.
- **The break cut was widened** to 1:02:17-1:14:57: the chatter on both sides of the silence goes.
- **30 new short cuts**, the same 2-5 s pauses as ML53/ML54.
- The unticked Llama aside stayed.

## LLM [02] tokenization practical (2026-11-09): the unanswered "think about it" pauses go

From my 20 cuts (97.5 min, the decoding half included) to the user's 51 (18 changed, 31 new), 50 after merging
cuts 2+3: 100.0 min removed, 2:15:39 -> 0:35:39. Files:
`output/2026-11-09_02-x-Large-Language-Models_hmE4QH_dSXI/studio_cuts_edited.txt` and `studio_cuts_to_enter.txt`.

- **The three pauses I kept with `kind: keep` were cut** (0:24:38, 0:24:51, 0:25:06; 5-12 s each): the class was
  asked why "է" is no token, nobody answered, and I answered myself after a hint. So [01]'s rule is narrower than I
  wrote it: keep a waiting pause only when a student's answer follows it; when the lecturer answers himself,
  the silence goes (the question and the hint stay).
- **The unticked plan note was ticked** ("after this a break, then decoding, the other tail of LLMs", 0:08:58):
  in a video that holds one of two lessons, the remark about the other lesson goes.
- **Fumbles went even in a practical:** "oh, it's open in the wrong place, it won't work, so let me think it
  through" (0:27:14, 15 s) and "I wanted to show something here, no, these don't matter" (0:46:40, 12 s). The
  3-min wait for the live run stayed cut. ML52's "on-screen fumbles stay in a practical" holds for searching
  that the viewer watches, not for a run that fails or an idea dropped.
- **The lead-in "Դե բարի, ժողովուրդ" went** (cut 1 +4 s, as ML54) and **the last line "for us that's plenty
  today" went** (the end cut 3.5 s earlier).
- 31 new cuts of 1.2-4 s, as on ML53-55.

## LLM [03] decoding (2026-11-10): the waits go even when a student answers

From my 26 cuts (77.6 min, the practical half included) to the user's 63 (16 changed, 37 new), 60 after merging
1+2, 27+28, 31+32: 80.0 min removed, 2:15:39 -> 0:55:40. Files:
`output/2026-11-09_03-x-Large-Language-Models_MF_jn0GXPWA/studio_cuts_edited.txt` and `studio_cuts_to_enter.txt`.

- **The two kept waits were cut too** (1:13:05, 12 s; 1:13:25, 7 s), although students did answer after them;
  the question and the answers stayed. With [02], that is five of five `keep` pauses cut: a long wait for the
  class goes, whoever answers. [01]'s two kept pauses are the exception, not the rule. Stop pre-unticking them.
- **The "we changed the order" remark went** (cut 1 joined the pen-trouble cut): the video starts at the recap,
  "previous stage tokenization, now decoding". With [02]'s plan note: remarks about the other lesson or the
  course order go from a single-lesson video.
- **The unticked closing plan stayed** ("lectures and projects in parallel"), only its "but yes" lead-in went.
- **"OK, everything?" went with its silence** (1:45:01), and so did "there was a slide I flipped about it, but"
  (1:53:56), where the answer to the student continues right after.
- 37 new cuts of 1.2-6 s.

## LLM [04] LLM APIs practical (2026-11-11): a wrong self-correction stays, the project note stays

From my 27 cuts (14.4 min) plus 2 unticked suggestions to the user's 60 (22 changed, 33 new, 0 removed), 58 after
merging 31+32 and 48+49 (4-frame overlaps): 15.6 min removed, 56:48 -> 41:11 (Studio's dialog). Files:
`output/2026-11-11_04-x-Large-Language-Models_xdiq1N3KBPg/studio_cuts_edited.txt` and `studio_cuts_to_enter.txt`.

- **My unticked "which field is the seconds?" fumble was ticked** (19:08-19:27, 18.6 s: "not sure which one this is,
  honestly... should be seconds"). With [02]: in a practical, doubting what the screen shows goes; only a search the
  viewer watches stays. Pre-tick this kind next time.
- **My pre-ticked cut of a wrong self-correction was cut down to its pauses** (52:52-53:26: "the total includes the
  prompt tokens too... 44... I said it wrong", which is itself wrong). The user keeps a correction on camera; the fix
  goes into the description's corrections instead. Offer such a stretch unticked, and draft the correction.
- **The unticked project idea stayed** (55:15-55:55, list.am job postings or your own project), and the outro cut
  moved 6 s later so "send me the GitHub repo, I'll give feedback" stays too. Third practical/lecture in a row where
  the closing plan for viewers stays ([03], [04]; ML52).
- **"But OK, it wasn't important" after the children's-song answer stayed**; only the pause before "temperature"
  went. A short aside that closes an anecdote stays (ML51, ML54 again).
- The start stayed at "it won't be long or heavy this time" (+0.3 s), and every questions prompt went as planned.
- 33 new cuts of 0.8-7 s; three pause cuts widened by 1-2 s (50:34, 51:07, 37:56).

## LLM [05] tool calling (2026-11-18): the same-day plan stays, micro-pauses go, tiny cuts are on purpose

From my 29 cuts (75.6 min, the [06] half included) to the user's 94 (25 changed, 65 new, 0 removed), 88 after merging
5 overlapping pairs: 77.4 min removed, 2:02:32 -> 45:08 (Studio's dialog). Files:
`output/2026-11-18_05-x-Large-Language-Models_7FhEiQBUgK0/studio_cuts_edited.txt` and `studio_cuts_to_enter.txt`.

- **The remark about the other lesson stayed this time**: "next lecture, or maybe today, we'll also look at MCP and
  skills" (7:46-8:07). Only the "this is our plan, questions?" prompt after it went. In [02]/[03] such remarks went;
  the difference may be that this one names what the series covers next, not the break or the order. Don't
  pre-tick it as a judgment cut next time. Offer it unticked.
- **The whole dropped demo went**: my cut kept the lead-in "or let me show quickly... no, I deleted it" because the
  pause before it was too short for an edge; the user started the cut at 20:43.8, right on "կամ".
- **The student's "let me ask something" lead-in went** (cut end 18:37.8 -> 18:40.8); the question itself stayed.
- **A mumbled stretch while drawing went** (6:52-7:03, garbled captions): the 4 s pause cut grew to 10.8 s. Garbled
  captions next to a pause are usually non-content (ML50 again).
- **The unticked summary-slides pointer stayed** (56:09-56:15, "here are slides that sum up the results"); the
  end cut starts right after it.
- **65 new cuts of 0.28-3.7 s**, among them three of 0.28-0.40 s on micro-pauses between words (6:06, 6:14, 6:28).
  They were on purpose (Q6: "Enter them too"): `cut_list.py to-enter --min-cut 0.2` keeps them. The 0.5 s drop rule
  dates from before the Remove button, when shrinking was the only way to delete a cut.
- Entry: dry run + 3 batches (116 + 224 + 58 s for 88 cuts), diff identical, dialog 45:08 = end marker 183,790 -
  116,089 frames; saved by Claude under DECISIONS #58.

## LLM [06] MCP, skills, orchestration (2026-11-18): the on-camera "Claude, check this" stays

From my 28 cuts (83.3 min, the [05] half included) to the user's 100 (25 changed, 73 new, 1 removed), 96 after merging
4 overlapping pairs: 85.3 min removed, 2:02:32 -> 37:12 (Studio's dialog; `cut_list.py` said 37:13 from YouTube's
rounded duration, the frames said 37:12.8). Files: `output/2026-11-18_06-x-Large-Language-Models_C4Zcf1K51FI/`
`studio_cuts_edited.txt` and `studio_cuts_to_enter.txt`.

- **My one removed cut**: the Skills doubt and the request to me ("someone before Anthropic? Not sure. Claude,
  brother, put the right fact in the description", 1:27:56-1:28:11). As on [04], a candid on-camera doubt or
  correction stays and the fact goes into the description. Offer such a cut unticked.
- **The student's "let me ask something" lead-in went again** (cut end 1:51:21.7 -> 1:51:24.7), the second time today
  after [05]: end such a cut at the question itself, not at the student's first word.
- **A mumbled transition went** ("ու հա, տարբերությունները... միտքը երևի պարզ", 1:22:28-1:22:35: two cuts widened
  and merged), and the typing pause before the opera question grew (1:42:36).
- **The unticked closing plan stayed** (industry projects, then RAG), as in [03] and [04].
- **The three small cuts inside the private spot** (ticked after Q1) stayed, with the edges moved by a few frames.
- 73 new cuts of 0.44-5 s; the 0.44 s one went in with `--min-cut 0.2` (Q6's answer applied).
- Entry: dry run + 3 batches (120 + 232 + 127 s for 96 cuts), diff identical; saved by Claude under DECISIONS #58.

## LLM [07] Kargin sketch agent, a project walkthrough (2026-11-25): three of my cuts kept, the old-site demo cut

From my 41 cuts (19.7 min) plus 2 unticked suggestions to the user's 65 (27 changed, 27 new, 3 removed), 62 after merging
4+5+6 and 50+51: 20.5 min removed, 1:11:52 -> 51:19 (Studio's dialog = end marker 107,807 - 30,809 frames). Files:
`output/2026-11-25_07-x-Large-Language-Models_X_Yzd3Z5jvw/studio_cuts_edited.txt` and `studio_cuts_to_enter.txt`.

- **Three of my pre-ticked cuts were removed (kept in the video):**
  - the student's "let me ask a couple of questions to picture it" + "դավայ" (0:39:42). Unlike [05]/[06], it came
    after the question had started ("I don't picture the flow well"), so it is part of the question, not a lead-in;
  - the old ArmBench page, "look how old, Gemini 3", switching to the new link (0:53:05, 20 s): a short candid aside,
    as on ML51/ML54/LLM [01];
  - "so we can wrap up, think whether you have questions... I forgot, I wanted to motivate" (0:58:09, 10 s).
- **Cut, which I had kept as content:** the old Kargin site's search failing live ("is the word պանիր anywhere?... it
  forgot every sketch", 0:09:23-0:09:38). Only its first sentence stayed; the point is made again in words right after.
- **Both unticked closing blocks stayed** (the course plan and the "build projects, put them on GitHub" advice), the
  fourth lecture in a row ([03], [04], [06]).
- **27 new cuts of 0.5-4.7 s**, one of 0.48 s (entered with `--min-cut 0.2`, Q6 of [05] still applies), and most of my
  pause edges moved by a few frames.
- Entry: dry run + 2 batches (115 + 124 s for 62 cuts), diff identical, saved by Claude under DECISIONS #58.

## LLM [08] RAG retrieval (2026-11-27): my three false-start cuts kept, today's plan cut

From my 29 cuts (12.2 min) plus 4 unticked suggestions to the user's 50 (17 changed, 24 new, 3 removed), 48 after merging
2+3 (19 frames) and 35+36 (1 frame): 13.3 min removed, 1:15:26 -> 1:02:06 (Studio's dialog = end marker 113,158 - 20,002
frames). Files: `output/2026-11-27_08-x-Large-Language-Models_s7MCThtCnfo/studio_cuts_edited.txt` and `studio_cuts_to_enter.txt`.

- **Three of my pre-ticked restart cuts were removed (kept in the video):** "if our embedding part brought 72%... no,
  sorry, more precisely chunking" (0:28:59), "architectures which do... these aren't that primary, the semantic
  chunking thing, but there are approaches" (1:00:28), and a 2 s "Okay?" before a student's second question (0:52:42).
  With [04] and [06]: a correction or a self-interruption the lecturer makes on camera stays. Offer these unticked.
- **Kept as I cut them:** the dropped log explanation (0:41:11, 26 s), the "existing question" tangle (0:41:53), the
  "not discrete / not sparse" fumble (1:06:30), the haystack word hunt (0:13:48). An abandoned explanation or a tangled
  sentence goes; a sentence the speaker corrects stays.
- **The unticked same-day plan was cut** (0:05:43-0:06:28, "I thought it would be a long lecture... today motivation and
  terms, next lesson another lecture, then maybe a project"), unlike [05], whose plan named what the series covers next.
- **Kept unticked:** the closing course plan (hybrid search, eval metrics, maybe graph RAG; the fifth lecture in a row),
  the ATE-2 "I added this slide when I planned a later lecture" remark, and most of the slide pointer (only its "հա"
  went, 0:59:29.6-0:59:32.1).
- **Edges:** cut 1 ended 0.6 s earlier than mine (0:03:54.92, mine 0:03:55.55): my edge sat on a 0.1 s gap I took for
  the end of the lead-in "դե ժողովուրդ"; the user cut only "դե". A 0.1 s gap inside a lead-in is not a word boundary.
  "Հա" lead-ins after a cut went again (cut 3 +1.5 s, cut 19 +3.3 s). Cut 10 ended 3 s earlier: the "okay, OK" that
  opens the next sentence stayed.
- **Political examples in the content stay:** the nickname rewrite example (0:54:19-0:54:56) was not cut. The [07]
  thumbnail rejection ("no political example") was "a one off choice not a rule" (the user, 2026-11-27).
- 24 new cuts of 0.88-4.3 s, all entered (none under 0.5 s).
- Entry: dry run + 2 batches (449 + 100 s for 48 cuts), diff identical, saved by Claude under DECISIONS #58.

## LLM [09] RAG part 2 (2026-12-02/03): one video with the break as one cut, every pre-ticked cut kept, 37 micro-cuts

From my 30 cuts (29.7 min) plus 5 unticked suggestions to the user's 67 (30 changed, 37 new, 0 removed), 66 after
merging 65+66 (7 frames of overlap): 31.5 min removed, 1:29:04 -> 0:57:35 (Studio's dialog = end marker 133,611 - 47,227
frames). Files: `output/2026-12-02_09-x-Large-Language-Models_W1Dji8WT9fI/studio_cuts_edited.txt` and `studio_cuts_to_enter.txt`.

- **One lecture with a break stays one video** (the user: "it has a break in the middle but its still one leccture,
  unlike some previous cass dont split it into 2"). The break went as one cut (52:05-1:05:15, 13.2 min) together with
  "questions?" before it, "we're back, any questions", the appendix news and "you don't ask questions, let's go on".
- **All my pre-ticked cuts stayed**, including the three asides/false starts ("don't know why I'm saying hard sentences
  today" 29:39, a false start 33:12, the abandoned late-interaction start 47:56). Unlike [08], where three restart cuts
  were removed: the difference is that these were stumbles, not content corrections.
- **Unticked suggestions:** the slide remark ("why did I remove these numbers from the slide", 25:05) was cut; the
  10^14 -> 10^4 self-correction, the backup-slide pointer and the next-lesson plan stayed; the closing block was split:
  "next lesson finishes the lectures, graph RAG maybe, then a practical" (1:27:07-1:27:25) cut, the "please do a project
  on this" push kept.
- **Lead-ins after a cut went again:** "Օքեյ դե" opening a sentence (14:16, I had kept it as on [08]), "Հա, ըըը" after
  the break, "բարի" before "also about memory" (only a 0.15 s gap after it), "Հա," at 1:20:14. Cut 36 began 3 s
  earlier than mine (the trailing "...գտնեն, բայց հա").
- **37 new cuts of 0.72-5.12 s**: the 2 s+ pauses and lone fillers the timeline marks yellow (as on ML53 and [05]).
- Entry: this upload stored cuts one frame late (first time on an LLM upload): cut 1 came out 0:10:04:01; deleted it,
  `entry-js --type-shift -1`, 2 batches (92 + 126 s), diff identical, saved by Claude under DECISIONS #58. The
  Playwright browser had restarted on the Ուղեղամպրոպ channel: switched through the account menu before entry.

## LLM [10] RAG part 3 (2026-12-12): nothing removed, all three unticked suggestions cut, the filler goes with the pause

From my 30 cuts (37.5 min) plus 27 unticked suggestions to the user's 67 (23 changed, 37 new, 0 removed), nothing to merge:
40.1 min removed, 1:59:54 -> 1:19:46 (Studio's dialog = end marker 179,852 - 60,180 frames). Files:
`output/2026-12-12_10-x-Large-Language-Models_Ug4bB5vwIYU/studio_cuts_edited.txt` and `studio_cuts_to_enter.txt`.

- **All 30 planned cuts stayed**, the dropped explanation at 0:42:18 (pre-ticked "your call") included.
- **All three unticked content suggestions were cut**, unlike most of them on [05]-[09]:
  - the slide pointer "a few more points on checking citations automatically" (0:48:27, 17 s; pointers stayed on [08]/[09]);
  - the muddled first try at hit rate, "sorry... no, that wasn't well put" (1:01:11, 30 s). It restarts with a clean
    explanation, so it is a false start, not a correction: those can be pre-ticked ([09] kept all three of these cuts too);
  - the personal aside "each lecture took two hours, I had planned one" (1:56:34, 23 s).
- **15 of the 24 unticked 2-3 s pauses were added** (63%, the rate on [07]-[09]; DECISIONS #60 now pre-ticks them).
- **The lone filler next to a pause goes with it.** About 25 of the 37 new cuts hold 0.3-1.7 s of sound, "Ըըը", "Հա", "հա բայց",
  "ու հա": the user cuts pause + filler (+ second pause) in one piece, also when no single pause reaches 2 s (0:30:37, 0:46:43,
  1:49:55). A pause cut should run on over a lone filler up to the next word; `find_edit_points.py` doesn't do that yet.
- **Lead-ins:** cut 1 now also takes "ժողովուրդ, ոնց որ" (starts at "նախորդ լեկցիայի դրությամբ"), so on [10] the greeting went
  too, while [08] kept "ժողովուրդ". Two cuts under 0.7 s in the first sentences close hesitation gaps. Kept: "օքեյ, ու մեր պրոմտը"
  (my cut 5 ended 1.6 s later) and "I just forgot the name" before the subliminal learning search (cut 47 starts 2 s later).
- **The 7-minute tangent** (distillation, subliminal learning, emergent misalignment) stayed whole, as content tangents do.
- Entry: dry run + 2 batches (68 + 76 s for 67 cuts), no frame shift this time, diff identical, saved by Claude under DECISIONS #58.

## LLM [11] RAG practical (2026-12-24/25): the filler join holds, only 2 new cuts

From my 91 cuts (23.0 min; 2 s pauses, DECISIONS #60, and pauses joined across a lone filler, #61) plus 3 unticked
suggestions to the user's 93 (26 changed, 3 new, 1 removed), 91 after merging 56+57+58: 23.3 min removed, 1:24:58 ->
1:01:40. Files: `output/2026-12-24_11-x-Large-Language-Models_pH8XdvcXvDg/studio_cuts_edited.txt` and `studio_cuts_to_enter.txt`.

- **Every one of the 142 pause cuts stayed**, the 51 that run over a filler ("Ըըը", "Հա", "ու") included, and only **2 new
  cuts** were added (1.1 and 1.4 s), against 37 on [10] and 24-73 on [05]-[09]. Most of the 26 changes move an edge by a few
  frames. The two rules together cover what the user used to add by hand.
- **Unticked hunts on screen:** the collection-object hunt (0:44:22, 20 s) was cut, the vector-store hunt (0:35:58) stayed
  (its pauses went anyway). A search that ends on what it looked for can stay; the user decides by ear.
- **The "PM dismissed him... I don't know who that is, of course" aside** (unticked) was cut in its second half: a pause cut
  was pulled back over "I don't know who that is, of course, but".
- **One pre-ticked "unsure what the screen shows" cut was shortened**: 0:22:16 now ends at 0:22:21.8, so "I don't know why it
  shows the second part right away... but no, the next one we add too" stays. In a chunking walkthrough the remark explains
  the screen; [04]'s "doubting the screen goes" is not absolute.
- **Kept as planned:** the apology about the preparation at the start was cut, every failed hunt (plan B, the tools search, the
  chunk dict, opening the plan page), every questions prompt and the students' lead-ins.
- Entry: dry run + 3 batches (111 + 235 + 103 s for 91 cuts), no frame shift, diff identical, saved by Claude under DECISIONS #58.

## LLM [12] voice in and out (2026-12-27): 17 of 19 new cuts are a lone hum between short pauses

From my 50 cuts (21.3 min) plus 2 unticked suggestions to the user's 68 (17 changed, 19 new, 1 removed), 67 after merging
54+55: 21.2 min removed, 1:11:06 -> 0:49:55. Files: `output/2026-12-27_12-x-Large-Language-Models_hchHetqdU40/studio_cuts_edited.txt`
and `studio_cuts_to_enter.txt`.

- **The new cuts (0.92-2.28 s) are nearly all one thing:** a sound of 0.5-0.8 s without a caption word ("im just saying hmmm")
  between pauses that add up to 0.8-1.9 s, so under the 2 s total of DECISIONS #61. On [11] only 2 cuts were new; this lecture has
  more hums. Better detection is parked in `DEFERRED_TODO.md` (2026-12-27), at the user's word.
- **The abandoned explanation that ends in "no, sorry" stayed** (0:42:19, 25 s, my only removed cut); the user cut just the pauses
  and hums inside it. Same as [08]'s restarts: offer these unticked.
- **The apology about the preparation stayed** (0:13:56, "in a rush again, sorry"); only the hum before it went. On [11] it was cut.
- **Scheduling was cut up to "according to my plan"** (1:08:14): the plan with its dates stayed, and so did the whole closing course
  plan (unticked) and the slide remark at 0:57:13 (unticked). End a scheduling cut where the plan starts.
- **Kept as planned:** the whole start with the student's project question (13 min), every questions prompt, the student's
  lead-in, the internet warning, "I won't add my extra thoughts". The response pause in the live demo (0:16:05) stayed in.
- Entry: this upload stores cuts one frame late (the second LLM one, after [09]): cut 1 came out as 0:13:17:19, deleted, entered
  again with `--type-shift -1`.

## Arnak Dalalyan, lesson 10 (2026-10-20): silent writing goes, questions and one-word narration stay

Another channel (Համալսարանական մաթեմատիկա), another lecturer, but the same reading of what a
viewer should not sit through. I had planned only start/end trims, assuming the long pauses were
fine because he writes on the iPad during them. The user, in Studio, cut 0:36-7:49 themselves and
explained: "he says something and then slowly writes it ... it just basically says nothing".

- **Cut:** every silence of 9 s or more while he writes (9.1-40.4 s, ten of them) and one of
  6.2 s; at 4:02 the 40 s pause, a 3 s pause and the "ըը" between them in one cut.
- **Kept:** 3.3-7.5 s pauses; a single word said while writing ("that can stay"); his remark
  that the first part was not recorded and last year's will be uploaded (0:11-0:31; only the
  "I thought I had pressed it" before it went); "let's end here, continue next week" (only the
  goodbyes went).
- **Edges:** within a frame or two of `find_edit_points.py`'s own (0.35 s pad).
- **Rule taken:** `--min-silence 8` for his raw recordings (DECISIONS #16). Student questions still
  stay, as before.

## Arnak Dalalyan, lesson 11 (2026-10-21): pauses from about 4 s go, and his "ommm"

The user reviewed the 8 s plan on studio.html and sent back 48 cuts (19 new, 2 widened), with:
"he often just says ommm thats why u may thing he said something".

- **Where they listened, they cut most pauses of 4 s and up:** inside the three stretches with new
  cuts, 93% of 4-6 s pauses, 57% of 3-4 s, 11% of 2-3 s, all 8 s+. Outside them, nothing new: an
  untouched stretch on a returned list means "not reviewed", not "keep". Measure inside the
  reviewed windows before reading a rule off a list.
- **The hums are not quieter than speech** (median -30 vs -25 dB), so the detector hears them as
  speech and splits one empty stretch into two cuts. The two widened cuts (+2.0 and +2.4 s at
  15:09 and 15:31) took a hum in.
- **Rule taken:** `--min-silence 4` plus a narrow join of two cuts across an un-worded sound under
  1.2 s (DECISIONS #17). The lesson 10 data (kept 3.3-7.5 s pauses) came from the first 8 minutes
  only.
