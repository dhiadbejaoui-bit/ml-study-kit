# Video generator

Builds the 5 narrated lesson videos: slides drawn with Pillow, voice made by Kokoro TTS, and everything assembled with FFmpeg.

## Files

| File | What it does |
|------|--------------|
| `content.py` | The script: scenes, bullet points and the narration text for each step. **Edit this to change what is said.** |
| `render.py` | Draws each slide and its diagram (1280×720). |
| `frames.py` | Saves every slide as a PNG in `fr/c<N>/`. |
| `gen_audio.py` | Turns the narration into speech WAV files in `audio/`. |
| `build.py` | Joins the slides and audio into `out/<Chapter>.mp4`, with crossfades between slides. |

## Setup

```bash
pip install -r requirements.txt     # also needs ffmpeg installed on your system
# download the voice model (about 340 MB) into this folder
curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
```

## Build

```bash
python frames.py 1 2 3 4 5        # draw the slides
python gen_audio.py 1 2 3 4 5     # make the voice (slowest step: about 1–2× real time on a CPU)
python build.py 1                 # build Chapter 1 (repeat for 2, 3, 4, 5)
```

Then copy the results to `../docs/v/ch<N>.mp4` to update the website.

**Tips**
- Change the voice in `gen_audio.py`, for example `am_michael` or `bf_emma`, and the speed with `speed=0.95`.
- `gen_audio.py` skips clips that already exist. If you edit a narration line, delete its WAV first.
- `build.py` reuses clips that are already built. Delete `clips/c<N>/` to rebuild a chapter from scratch.
