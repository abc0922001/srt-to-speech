# srt-to-speech

## Project Overview
This project is a tool to generate spoken audio tracks from SRT subtitle files. It uses Microsoft Edge's TTS engine (via `edge-tts`) to convert subtitle text into speech, ensuring the audio fits within the specific time duration of each subtitle segment by automatically speeding up the audio if necessary.

## Key Features
-   **SRT Parsing**: Reads standard `.srt` files.
-   **Text-to-Speech**: Uses `edge-tts` for high-quality voice generation.
-   **Smart Timing**: Calculates the duration of each subtitle and adjusts the speech speed to fit the time window (with a buffer).
-   **Audio Assembly**: Concatenates all segments into a single continuous audio track synced to the original subtitle timings.

## Dependencies
-   **Python**: >= 3.12
-   **Package Manager**: `uv` (implied by `uv.lock`, but standard `pip` works too)
-   **External Tools**: `ffmpeg` (required for the shell script and helpful for processing)

### Python Libraries
-   `edge-tts`: For TTS generation.
-   `pydub`: For audio manipulation (speed adjustment, overlay).
-   `pysrt`: For parsing subtitle files.

## Setup

1.  **Install Dependencies**:
    Using `uv`:
    ```bash
    uv sync
    ```
    Or using `pip`:
    ```bash
    pip install -e .
    ```

2.  **Environment**:
    Ensure `ffmpeg` is installed and available in your system PATH if you plan to use `pydub`'s advanced features or the provided shell script.

## Usage

### Generating Audio from SRT
1.  **Prepare Input**: Place your subtitle file named `input.srt` in the project root (or modify `SRT_FILE` in `srt_tts.py`).
2.  **Run the Script**:
    ```bash
    python srt_tts.py
    ```
3.  **Output**: The script generates a file named `video.webm` (currently configured as MP3 format audio inside a file named .webm).
    *   *Note: The output filename and format are defined in `srt_tts.py`.*

### Merging with Video (Optional)
A helper script `join_audio_video.sh` is provided to merge video and audio streams using `ffmpeg`.
*   **Input**: Expects `video.webm` and `audio.webm`.
*   **Output**: `output.webm`.
*   *Note: You may need to adjust the filenames in this script to match your actual output.*

## Configuration
Key settings can be modified directly in `srt_tts.py`:

```python
SRT_FILE = "input.srt"           # Input subtitle file
OUTPUT_FILE = "video.webm"       # Output audio filename
VOICE = "zh-TW-HsiaoChenNeural"  # TTS Voice model
SPEED_BUFFER = 0.9               # Safety buffer for duration calculation
TEMP_DIR = Path("temp_audio")    # Temporary directory for segments
```

## Architecture
-   **`srt_tts.py`**:
    -   Parses subtitles.
    -   Iterates through entries, calculating `start_ms` and `end_ms`.
    -   Generates raw audio using `edge-tts`.
    -   Checks duration: if generated audio is longer than the subtitle slot, it speeds it up.
    -   Overlays all segments onto a silent base track to preserve timing.
    -   Exports final audio.
