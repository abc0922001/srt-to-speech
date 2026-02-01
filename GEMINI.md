# srt-to-speech

## Project Overview
This project is a tool designed to convert SRT subtitle files into synchronized spoken audio tracks. It leverages Microsoft Edge's TTS engine (`edge-tts`) for high-quality speech synthesis and intelligently adjusts the playback speed of each segment to fit within the corresponding subtitle's time duration.

## Key Features
-   **SRT Parsing**: Reads standard `.srt` subtitle files using `pysrt`.
-   **Text-to-Speech**: Generates audio using `edge-tts` (default voice: `zh-TW-HsiaoChenNeural`).
-   **Auto-Speed Adjustment**: Calculates the available time window for each subtitle. If the generated audio exceeds this window (minus a buffer), it is automatically sped up using `pydub`.
-   **Audio Assembly**: Concatenates individual audio segments into a single continuous track (`output.mp3`), preserving the original timing of the subtitles.

## Dependencies
-   **Python**: >= 3.12
-   **Package Manager**: `uv` (recommended) or `pip`.
-   **System Tools**: `ffmpeg` (Required for `pydub` audio processing and the merging script).

### Python Libraries
-   `edge-tts`: Text-to-speech generation.
-   `pydub`: Audio manipulation (speedup, overlay).
-   `pysrt`: Subtitle parsing.

## Setup & Installation

1.  **Clone the Repository**:
    ```bash
    git clone https://github.com/abc0922001/srt-to-speech.git
    cd srt-to-speech
    ```

2.  **Install Dependencies**:
    Using `uv`:
    ```bash
    uv sync
    ```
    Or using `pip`:
    ```bash
    pip install edge-tts pydub pysrt
    ```

## Usage

### Generating Audio
1.  **Prepare Input**: Place your subtitle file named `input.srt` in the project root.
2.  **Run the Script**:
    ```bash
    python srt_tts.py
    ```
3.  **Output**: The script generates an audio file named `output.mp3`.

### Merging with Video (Optional)
A shell script `join_audio_video.sh` is available to merge the generated audio with a video file.
*   **Command**: `bash join_audio_video.sh`
*   **Inputs**: Expects `video.webm` (video source) and `output.mp3` (generated audio).
*   **Output**: `output.webm`.

## Configuration
Configuration variables are defined at the top of `srt_tts.py`:

```python
SRT_FILE = "input.srt"           # Input subtitle file
OUTPUT_FILE = "output.mp3"       # Output audio filename
VOICE = "zh-TW-HsiaoChenNeural"  # TTS Voice model
SPEED_BUFFER = 0.9               # Safety buffer (90% of available time used)
TEMP_DIR = Path("temp_audio")    # Temporary storage for audio segments
```

## Architecture
-   **`srt_tts.py`**: Main application logic.
    -   Parses `SRT_FILE`.
    -   Iterates through subtitles to calculate duration and generate TTS.
    -   Applies speed-up logic if needed.
    -   Overlays segments onto a silent track based on `start_ms`.
    -   Exports the final mix to `OUTPUT_FILE`.
    -   Cleans up temporary files.
-   **`join_audio_video.sh`**: Helper script invoking `ffmpeg` to combine video and audio streams.
