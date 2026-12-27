# [12] Voice in and out - correctness review (Opus 5.6, 2026-12-27)

Checked against the deck `llms/05_voice/12_voice.pdf` (course repo) and frames of the recording. Raw times.

## Clear mistakes

None found, so no corrections block.

## Minor (not worth a note)

| Raw | Said | Remark |
|---|---|---|
| 0:22:38 | "two bits" (caption) | Two bytes a number (slides 5, 6); may be the captions, and the 37,000 numbers = 75 KB that follow are right |
| 0:38:49-0:39:48 | 7 s, 10 s, 16 s | Rounded from 7.5, 9.7 and 15.8 s (slide 14) |

## Checked and correct

- 2 ms of sound = 32 numbers; the question = about 37,000 numbers, 75 KB, against 72 bytes of text (slide 5).
- WAV carries its label, PCM is the bare list; read at twice the rate it is twice as fast and half as long (slide 6).
- About 25 sound tokens a second (slide 8).
- 21 s one after another, 15 s sentence by sentence, first sound at second 3, 12 s of speech (slides 17, 18).
- LiveKit's default splitter does not know the Armenian full stop (slide 19).
- The detector looks at 32 ms at a time; 400-500 ms of silence as the usual limit, 500 ms in our bot (slides 23, 24).
- Word error rate example: one wrong, one missing, one invented over 6 words = 50% (slide 35).
- ArmBench-ASR: a Gemini model is first, and it is closed (the page on screen at 1:03:50).
