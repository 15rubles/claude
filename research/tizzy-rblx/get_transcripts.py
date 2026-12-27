"""Save timestamped transcripts of every video on a YouTube channel, for private reading.

Run it on your own computer:
    pip install -U yt-dlp
    python get_transcripts.py https://www.youtube.com/@tizzyrblx12 OUTPUT_FOLDER

Videos already saved are skipped, so it is safe to run again. It stops at the first refusal
from YouTube instead of retrying, so if it stops, wait a while and run it again.
The transcripts are the author's words: keep them private, do not commit or publish them.
"""
import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path

PAUSE_SECONDS = 8
YTDLP = [sys.executable, "-m", "yt_dlp"]


def to_text(json3, block_ms=20000):
    lines, words, start = [], [], None
    for event in json3.get("events", []):
        text = "".join(s.get("utf8", "") for s in event.get("segs", [])).strip()
        if not text:
            continue
        at = event["tStartMs"]
        if start is not None and at - start >= block_ms:
            lines.append((start, words))
            words, start = [], None
        if start is None:
            start = at
        words.append(" ".join(text.split()))
    if words:
        lines.append((start, words))
    return "\n".join(f"[{s // 60000}:{s // 1000 % 60:02d}] {' '.join(w)}" for s, w in lines)


def main(channel, out):
    out.mkdir(parents=True, exist_ok=True)
    listing = subprocess.run(
        YTDLP + ["--flat-playlist", "-J", channel.rstrip("/") + "/videos"],
        capture_output=True, text=True, encoding="utf-8")
    if listing.returncode:
        sys.exit("Could not list the channel:\n" + listing.stderr[-800:])
    videos = json.loads(listing.stdout)["entries"]
    for n, video in enumerate(videos, 1):
        target = out / f"{video['id']}.txt"
        if target.exists():
            print(f"{n}/{len(videos)} already saved: {video['title']}")
            continue
        with tempfile.TemporaryDirectory() as tmp:
            run = subprocess.run(
                YTDLP + ["--skip-download", "--write-subs", "--write-auto-subs",
                         "--sub-langs", "en-orig,en", "--sub-format", "json3",
                         "--sleep-subtitles", "3", "-o", str(Path(tmp) / "%(id)s.%(ext)s"),
                         f"https://www.youtube.com/watch?v={video['id']}"],
                capture_output=True, text=True, encoding="utf-8")
            files = sorted(Path(tmp).glob("*.json3"), key=lambda p: "orig" not in p.name)
            if not files:
                saved = len(list(out.glob("*.txt")))
                sys.exit(f"Stopped at {video['title']} ({saved}/{len(videos)} saved):\n{run.stderr[-800:]}")
            body = to_text(json.loads(files[0].read_text(encoding="utf-8")))
        target.write_text(f"# {video['title']}\n# https://www.youtube.com/watch?v={video['id']}\n\n{body}\n",
                          encoding="utf-8")
        print(f"{n}/{len(videos)} saved: {video['title']}")
        time.sleep(PAUSE_SECONDS)
    print(f"Done: {len(videos)} transcripts in {out}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], Path(sys.argv[2]))
