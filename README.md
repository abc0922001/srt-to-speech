# SRT 轉語音工具 (srt-to-speech)

這是一個將 SRT 字幕檔案轉換為語音軌道的工具。它使用 Microsoft Edge 的 TTS 引擎，並能根據字幕的時間軸自動調整語速，確保語音與字幕精確同步。

## 功能特色

- **SRT 解析**：支援標準的 `.srt` 字幕格式。
- **高品質語音**：整合 `edge-tts`，提供流暢、自然的語音合成。
- **自動语速調節**：系統會計算每個字幕段落的容納時間，若語音過長則會自動加速，確保不超時。
- **精準同步**：利用音軌疊加（Overlay）技術，確保每一段語音都對齊原始字幕的開始時間。

## 開發環境要求

- **Python**: 3.12 或更高版本
- **FFmpeg**: 必須安裝於系統中（`pydub` 處理音訊及合併腳本所需）

## 安裝步驟

1. **複製專案**：
   ```bash
   git clone https://github.com/abc0922001/srt-to-speech.git
   cd srt-to-speech
   ```

2. **安裝依賴套件**：
   建議使用 `uv` 管理：
   ```bash
   uv sync
   ```
   或是使用 `pip`：
   ```bash
   pip install edge-tts pydub pysrt
   ```

## 使用方法

### 1. 生成語音軌
將您的字幕檔案命名為 `input.srt` 並放在專案根目錄，然後執行：
```bash
python srt_tts.py
```
執行完成後，預設會產生一個名為 `video.webm` 的音訊檔案（內容為 MP3 格式）。

### 2. 合併影音（選用）
如果您已經有影片軌道，可以使用提供的 Shell 腳本進行合併：
```bash
bash join_audio_video.sh
```
*注意：執行前請確認腳本內的檔案名稱與您的實際檔案相符。*

## 腳本配置

您可以直接修改 `srt_tts.py` 開頭的配置區段：

```python
SRT_FILE = "input.srt"           # 輸入的字幕檔名
OUTPUT_FILE = "output.mp3"       # 輸出的音訊檔名
VOICE = "zh-TW-HsiaoChenNeural"  # 使用的語音模型（預設：曉臻）
SPEED_BUFFER = 0.9               # 時間緩衝比例（預留 10% 空間避免擠迫）
```

## 依賴專案

- [edge-tts](https://github.com/rany2/edge-tts) - Microsoft Edge TTS 接口
- [pydub](https://github.com/jiaaro/pydub) - 音訊處理
- [pysrt](https://github.com/byroot/pysrt) - SubRip 字幕解析
