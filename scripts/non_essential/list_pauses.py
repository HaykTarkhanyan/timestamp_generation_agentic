"""List the pauses of a recording, so content-cut edges can be put inside them on the first try.

Uses find_edit_points.py's own levels and sound mask, so a time printed here as silent is one that script accepts.
The mask is cached in <dir>/audio/<id>_sound.npy: the first call takes ~10 s for 2 h, later ones under 1 s.

    python scripts/non_essential/list_pauses.py --output-dir output/<dir> --at 0:17:10 0:21:06 --window 8
        # every pause of 0.15 s+ within 8 s of each time: start - end, length, middle (the time to write down)
    python scripts/non_essential/list_pauses.py --output-dir output/<dir> --annotate <file>
        # transcript.txt with every pause of --min s (default 1.5) written in between the lines
"""
import argparse
import logging
import sys
from pathlib import Path

import numpy as np

Path("logs").mkdir(exist_ok=True)
logging.basicConfig(level=logging.INFO, format="%(message)s",
                    handlers=[logging.StreamHandler(sys.stdout),
                              logging.FileHandler("logs/list_pauses.log", encoding="utf-8")])
log = logging.getLogger(__name__)
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import find_edit_points as fep  # noqa: E402


def load_sound(out_dir: Path) -> np.ndarray:
    wavs = list((out_dir / "audio").glob("*_16k.wav"))
    if len(wavs) != 1:
        raise FileNotFoundError(f"expected one *_16k.wav in {out_dir / 'audio'}, found {len(wavs)}")
    cache = wavs[0].with_name(wavs[0].name.replace("_16k.wav", "_sound.npy"))
    if cache.exists() and cache.stat().st_mtime > wavs[0].stat().st_mtime:
        return np.load(cache)
    sound = fep.levels(out_dir)[-1]
    np.save(cache, sound)
    return sound


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--output-dir", type=Path, required=True)
    ap.add_argument("--at", nargs="*", default=[], help="times H:MM:SS to list the pauses around")
    ap.add_argument("--window", type=float, default=6.0, help="seconds either side of each --at time")
    ap.add_argument("--min", type=float, default=1.5, help="shortest pause for --annotate, in seconds")
    ap.add_argument("--annotate", type=Path, help="write the transcript with the pauses between its lines here")
    args = ap.parse_args()
    sound = load_sound(args.output_dir)
    a, b = fep.runs(~sound)
    pauses = [(s / 100, e / 100) for s, e in zip(a, b)]
    for t in args.at:
        c = fep.parse_t(t)
        log.info(f"--- {t}")
        for s, e in pauses:
            if e - s >= 0.15 and e >= c - args.window and s <= c + args.window:
                log.info(f"  {fep.fmt_t(s, 2)} - {fep.fmt_t(e, 2)}  {e - s:6.2f} s   mid {fep.fmt_t((s + e) / 2, 2)}")
    if args.annotate:
        rows = fep.load_transcript(args.output_dir / "transcript.txt")
        items = [(r[0], 1, f"{r[1]}  {r[2]}") for r in rows]
        items += [(s, 0, f"        [pause {e - s:.1f} s  {fep.fmt_t(s)}-{fep.fmt_t(e)}]")
                  for s, e in pauses if e - s >= args.min]
        args.annotate.write_text("\n".join(x[2] for x in sorted(items)) + "\n", encoding="utf-8")
        log.info(f"Wrote {args.annotate}: {len(rows)} lines, {len(items) - len(rows)} pauses of {args.min:g} s+")


if __name__ == "__main__":
    main()
