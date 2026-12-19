# YouTube Transcript

Get the transcript of a YouTube video, a whole channel, a playlist or a search, as text, SRT subtitles or JSON.

A small Python program that turns YouTube videos into text. Give it one link, or a whole channel or playlist, and save the words as text or as subtitles with times. It works the same on your computer and on a server.

## Start

1. Download [youtube_transcript.py](https://raw.githubusercontent.com/socialrows/youtube-transcript/main/youtube_transcript.py). It needs Python 3.9 or newer and no other packages.
2. Create a free key at [socialrows.com](https://socialrows.com/dashboard/api-keys). 100 requests are free, no card needed.
3. Open the file and put your key where it says `YOUR_API_KEY`. Or set it as `SOCIALROWS_API_KEY`, that is safer if you share your code.

Then try it:

**Subtitles for a video**

```
python youtube_transcript.py video "https://www.youtube.com/watch?v=dQw4w9WgXcQ" --format srt
```

**Give a whole channel to ChatGPT or Claude**

```
python youtube_transcript.py channel NASA --most 20
```

**Read what the top videos of a topic say**

```
python youtube_transcript.py search "marathon training" --most 10
```

## What you get

One file per video in the folder `transcripts`. With `--format srt` it looks like this, ready for a video editor or player:

```
1
00:00:01,360 --> 00:00:03,040
A breathtaking new view of the universe,
```

## Commands

| Command | You give it | You get | Credits per page |
|---|---|---|---|
| `video` | link | The transcript of one or more videos | 1 |
| `channel` | channel | The transcripts of the latest videos of a channel | 1 + 1 per video |
| `playlist` | link | The transcripts of a playlist | 1 + 1 per video |
| `search` | words | The transcripts of the videos that match words | 1 + 1 per video |

You can give several at once, with spaces between them.

- `--most 20`: how many videos per channel, playlist or search, 10 if you leave it out
- `--format srt`: `txt`, `srt` or `json`
- `--folder words`: where the files go
- `--language de`: two letters, the spoken language if you leave it out

## In your own code

```python
from youtube_transcript import links, transcript

for url in links("channel", "NASA", most=5):
    print(transcript(url)["text"])
```

## In Claude, Codex or Cursor

You can also just ask your assistant. One command connects it:

```
npx -y socialrows-youtube-transcript-mcp install claude
```

Use `codex` or `cursor` instead of `claude` if you like. Then ask: "Sum up this lecture and list every book it mentions." [More about it](https://socialrows.com/youtube-transcript-mcp)

## Good to know

- **What does it cost?** 100 requests are free. After that you buy credits once, from $49 for 25,000, and they never expire. Failed and empty requests are free. [Prices](https://socialrows.com/pricing)
- **What does it read?** Only what everybody can see. Private accounts and deleted content don't work.
- **May I use the data?** Public posts can still contain personal data and other people's work. Please respect the law and the rules that apply to you.
- **Something doesn't work?** [Open an issue](https://github.com/socialrows/youtube-transcript/issues) or write to hello@socialrows.com.

More: [all endpoints](https://socialrows.com/youtube-api), [documentation](https://socialrows.com/docs)

The program is free to use under the MIT license. The data comes from the [SocialRows](https://socialrows.com) API. Not affiliated with the platforms named here.
