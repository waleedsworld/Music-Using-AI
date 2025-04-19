"""Loop a short AI-generated video under a full-length track and mux them together.

Feed it any audio + video and it stretches the clip (by looping) to the exact
length of the song, glues the audio on top, and writes a finished music video.

Works with MoviePy 2.x. Run ``python main.py --help`` for all the knobs.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from moviepy import AudioFileClip, VideoFileClip, vfx

# Bundled "vibe coding" demo assets — the two tracks that ship with the repo.
PRESETS = {
    "male": {
        "audio": "Vibe_coding_male.mp3",
        "video": "male.mp4",
        "output": "final_male/final_song_male.mp4",
    },
    "female": {
        "audio": "Vibe_coding_female.mp3",
        "video": "female.mp4",
        "output": "final_female/final_song_female.mp4",
    },
}


def combine_audio_video(
    audio_path: str,
    video_path: str,
    output_path: str,
    *,
    video_codec: str = "libx264",
    audio_codec: str = "aac",
) -> str:
    """Loop ``video_path`` to match ``audio_path`` and render to ``output_path``.

    Returns the output path on success. Raises ``FileNotFoundError`` if either
    input is missing so callers get a clean, obvious error instead of a crash
    deep inside FFmpeg.
    """
    for label, path in (("audio", audio_path), ("video", video_path)):
        if not Path(path).is_file():
            raise FileNotFoundError(f"{label} file not found: {path}")

    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)

    audio = video = final = None
    try:
        audio = AudioFileClip(audio_path)
        video = VideoFileClip(video_path)

        print(
            f"audio: {audio.duration:.1f}s  |  video: {video.duration:.1f}s  "
            f"-> looping video to {audio.duration:.1f}s"
        )

        # MoviePy 2.x: apply effects via with_effects, then trim to the exact
        # audio length and attach the soundtrack.
        looped = video.with_effects([vfx.Loop(duration=audio.duration)])
        final = looped.with_audio(audio).subclipped(0, audio.duration)

        final.write_videofile(
            output_path,
            codec=video_codec,
            audio_codec=audio_codec,
        )
        print(f"done -> {output_path}")
        return output_path
    finally:
        for clip in (final, video, audio):
            if clip is not None:
                clip.close()


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Loop a short video under a song and render a finished music video."
        )
    )
    parser.add_argument(
        "--voice",
        choices=sorted(PRESETS),
        help="Use one of the bundled demo presets (male/female).",
    )
    parser.add_argument("--audio", help="Path to the audio track (mp3/wav/...).")
    parser.add_argument("--video", help="Path to the source video clip.")
    parser.add_argument("--output", help="Where to write the finished video.")
    parser.add_argument(
        "--video-codec", default="libx264", help="FFmpeg video codec (default: libx264)."
    )
    parser.add_argument(
        "--audio-codec", default="aac", help="FFmpeg audio codec (default: aac)."
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)

    # Default to the "male" demo preset; any explicit --voice or path wins.
    preset = PRESETS.get(args.voice, PRESETS["male"])
    audio = args.audio or preset["audio"]
    video = args.video or preset["video"]
    output = args.output or preset["output"]

    try:
        combine_audio_video(
            audio,
            video,
            output,
            video_codec=args.video_codec,
            audio_codec=args.audio_codec,
        )
    except FileNotFoundError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
