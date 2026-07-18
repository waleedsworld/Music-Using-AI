# 🎵 Music Using AI — Vibe-Code Your Own Music Video

![Guide Cover](./Cover.png)

Ever wanted to drop a track and a music video without owning a studio, a band,
or a single ounce of rhythm? Same. **Music Using AI** is a hands-on playbook plus
a tiny Python tool that takes you from _"I have a vibe"_ to _"here's my finished
music video"_ — using free/AI tools for the music, lyrics, and visuals, and a
little FFmpeg glue to bring it all together.

Think of it as: **AI writes the song, AI shoots the video, and this repo does the
boring editing so you don't have to.** 🎬

> **Live demo — deploying soon.** In the meantime, the rendered sample videos live
> in [`final_male/`](./final_male) and [`final_female/`](./final_female).

---

## ✨ What's in the box

- 🧠 **A full creative guide** — the exact tool-chain for going from idea → song →
  lyrics → video → final cut (see [The Playbook](#-the-playbook) below).
- 🐍 **`main.py`** — a small, dependency-light CLI that loops a short video clip to
  match the length of your song and muxes the audio on top.
- 🎧 **Two ready-made demo tracks** (`Vibe_coding_male.mp3` / `Vibe_coding_female.mp3`)
  with matching clips so you can render a finished video in one command.
- 🎞️ **Sample outputs** already rendered in `final_male/` and `final_female/`.

---

## 🚀 Quick start (beginner-friendly, nothing assumed)

### 1. Prerequisites

You need two things installed:

- **Python 3.9+** — check with `python3 --version`.
- **FFmpeg** — the video engine under the hood.
  - macOS: `brew install ffmpeg`
  - Ubuntu/Debian: `sudo apt install ffmpeg`
  - Windows: [download from ffmpeg.org](https://ffmpeg.org/download.html) and add it to your PATH.

### 2. Grab the code

```bash
git clone https://github.com/waleedsworld/Music-Using-AI.git
cd Music-Using-AI
```

### 3. Set up a virtual environment (keeps your system Python tidy)

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 4. Render your first video 🎉

```bash
python main.py --voice male
```

That loops `male.mp4` under `Vibe_coding_male.mp3` and writes the finished cut to
`final_male/final_song_male.mp4`. Swap in `--voice female` for the other demo.

---

## 🎛️ Using the tool with your own files

`main.py` is a proper little CLI — point it at any audio + video and it does the rest:

```bash
python main.py \
  --audio my_song.mp3 \
  --video my_clip.mp4 \
  --output out/my_music_video.mp4
```

| Flag            | What it does                                             |
| --------------- | -------------------------------------------------------- |
| `--voice`       | Use a bundled demo preset: `male` or `female`.           |
| `--audio`       | Path to your soundtrack (mp3, wav, m4a…).                |
| `--video`       | Path to the short clip to loop.                          |
| `--output`      | Where to save the finished video.                        |
| `--video-codec` | FFmpeg video codec (default `libx264`).                  |
| `--audio-codec` | FFmpeg audio codec (default `aac`).                      |

Run `python main.py --help` any time for the full list.

**How it works:** the clip is looped just long enough to cover the whole song,
trimmed to the song's _exact_ duration, and the audio is stitched on top — so a
10-second loop happily becomes a 3-minute music video with zero visible seams.

---

## 📖 The Playbook

The full creative workflow, from a spark of an idea to a polished upload.

### 1. Music ideation — Google MusicFX DJ
Head to [Google MusicFX DJ](https://labs.google/fx/tools/music-fx-dj) and play with:
- Tempo adjustments
- Beat patterns
- Genre mixing
- Sound layering

**Reference vibe (Punjabi + Western fusion):** Punjabi folk instruments (Tumbi, Dhol),
Western trap beats, deep bass lines, and electronic synths.

### 2. Creating the soundtrack — Google MusicFX
Use [Google MusicFX](https://labs.google/fx/tools/music-fx) with a structured prompt:

```text
Style: Punjabi-Western Fusion
Tempo: Medium-fast (128-135 BPM)
Primary Instruments: Dhol, 808 Bass, Synthesizer, Electric Guitar
Mood: Energetic, confident, modern
Additional Elements: Traditional Punjabi hooks, Western trap percussion, electronic bass drops
```

### 3. Lyrics generation — Suno AI
Structure your lyrics with clear section tags:

```text
[Intro]
{instrumental build-up with dhol and bass}

[Verse 1]
...

[Chorus]
...

[Bridge]
...

[Outro]
...
```

**Tips:** use descriptive tags per section, add emotion/tone indicators, specify the
vocal style, and note tempo/rhythm.

### 4. Video creation — Google Veo-2
Generate clips on [Replicate · Google Veo-2](https://replicate.com/google/veo-2). Keep
prompts generic and scene-focused so the loop stays seamless:

```text
A dynamic urban setting with modern architecture, blending traditional and
contemporary elements. Smooth transitions between city scenes and cultural moments,
with vibrant colors and flowing movement matching the music's energy.
```

### 5. Stitch it together — this repo
Drop your generated song + clip into the folder and run `main.py` (see above). Out
comes a full-length music video, perfectly synced.

### 6. Final production — Canva (optional polish)
Import the rendered video into an [audio-visualization template](https://www.canva.com/),
add visualizer effects, transitions, and text overlays, then export.

---

## 💡 Tips for best results

- Keep video prompts generic and scene-focused so loops don't jump.
- Use clear section markers in your lyrics.
- Test a few tempo combinations in MusicFX before committing.
- Let the tool handle audio–video sync — that's its whole job.
- Layer effects gradually in the final polish pass.

---

## 🗂️ Project layout

```
Music-Using-AI/
├── main.py                 # the CLI: loop + mux audio into a music video
├── requirements.txt        # Python dependencies (moviepy)
├── Cover.png               # guide cover art
├── male.mp4 / female.mp4   # demo source clips
├── Vibe_coding_*.mp3       # demo soundtracks
├── Track_by_Google_FX.mp3  # extra MusicFX sample
├── final_male/             # rendered demo output
└── final_female/           # rendered demo output
```

---

## 🤝 Contributing

Ideas, presets, and prompt recipes are welcome — open an issue or a PR. This started
as a personal "can I vibe-code a whole music video?" experiment, and it's more fun
with company.

## 📜 License

Released under the [MIT License](./LICENSE). The AI-generated demo assets are here for
illustration — swap in your own for anything you publish.
