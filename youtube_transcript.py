"""YouTube Transcript: get the transcript of a YouTube video, a whole channel, a playlist or a search, as text, SRT subtitles or JSON.

python youtube_transcript.py video "https://www.youtube.com/watch?v=dQw4w9WgXcQ" --format srt
python youtube_transcript.py channel NASA --most 20
python youtube_transcript.py search "marathon training" --most 10

Needs Python 3.9 or newer and no other packages.
"""
import argparse
import json
import os
import sys
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

API_KEY = os.getenv("SOCIALROWS_API_KEY") or "YOUR_API_KEY"  # free at https://socialrows.com/dashboard/api-keys

LISTS = {  # where the videos come from: (endpoint, option)
    "channel": ("youtube/posts", "username"),
    "playlist": ("youtube/playlist-items", "url"),
    "search": ("youtube/search", "query"),
}


def get(endpoint, **options):
    """One page of results."""
    query = urlencode({k: v for k, v in options.items() if v})
    request = Request(f"https://api.socialrows.com/v1/{endpoint}?{query}", headers={"X-API-Key": API_KEY, "User-Agent": "youtube-transcript"})
    try:
        with urlopen(request, timeout=120) as response:
            return json.load(response)
    except HTTPError as e:
        raise RuntimeError(json.load(e)["error"]["message"]) from None


def links(source, target, most=10):
    """The videos of a channel, a playlist or a search."""
    if source == "video":
        return [target]
    endpoint, option = LISTS[source]
    found, cursor = [], None
    while len(found) < most:
        page = get(endpoint, cursor=cursor, **{option: target})
        new = [v["content_url"] for v in page["data"] if v["content_url"] not in found]
        found, cursor = found + new, page["next_cursor"]
        if not cursor or not new:
            break
    return found[:most]


def transcript(url, language=None):
    """The words of one video: {"text": "...", "segments": [{"start_seconds": ..., "duration_seconds": ..., "text": ...}]}"""
    return get("youtube/transcript", url=url, language=language)["data"][0]


def srt(segments):
    def clock(s):
        return f"{int(s // 3600):02}:{int(s // 60 % 60):02}:{int(s % 60):02},{int(s * 1000 % 1000):03}"
    return "\n".join(f"{n}\n{clock(s['start_seconds'])} --> {clock(s['start_seconds'] + s['duration_seconds'])}\n{s['text']}\n" for n, s in enumerate(segments, 1))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Saves the transcripts of YouTube videos as files.")
    parser.add_argument("source", choices=["video", *LISTS])
    parser.add_argument("targets", nargs="+", help="links, channels or words to search for")
    parser.add_argument("--most", type=int, default=10, help="videos per channel, playlist or search, 10 if you leave it out")
    parser.add_argument("--format", choices=["txt", "srt", "json"], default="txt")
    parser.add_argument("--language", help="two letters, the spoken language if you leave it out")
    parser.add_argument("--folder", default="transcripts")
    args = parser.parse_args()
    Path(args.folder).mkdir(exist_ok=True)
    for target in args.targets:
        try:
            for url in links(args.source, target, args.most):
                try:
                    words = transcript(url, args.language)
                except RuntimeError as e:  # for example a video without speech
                    print(f"{url}: {e}", file=sys.stderr)
                    continue
                file = Path(args.folder) / f"{words['platform_content_id']}.{args.format}"
                file.write_text({"txt": words["text"], "srt": srt(words["segments"]), "json": json.dumps(words, indent=2, ensure_ascii=False)}[args.format], encoding="utf8")
                print(f"{url} -> {file}")
        except RuntimeError as e:
            print(f"{target}: {e}", file=sys.stderr)
