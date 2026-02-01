import pysrt
from pydub import AudioSegment
import edge_tts
import asyncio
import os
from pathlib import Path

# ===== 配置 =====
SRT_FILE = "input.srt"
OUTPUT_FILE = "output.mp3"
VOICE = "zh-TW-HsiaoChenNeural"
SPEED_BUFFER = 0.9
TEMP_DIR = Path("temp_audio")

# ===== 主邏輯 =====
async def generate_timed_audio():
    # 建立臨時目錄
    TEMP_DIR.mkdir(exist_ok=True)
    
    # 解析字幕
    subs = pysrt.open(SRT_FILE, encoding='utf-8')
    audio_segments = []
    
    for i, sub in enumerate(subs):
        # 計算時間窗口
        start_ms = sub.start.ordinal
        if i + 1 < len(subs):
            end_ms = subs[i + 1].start.ordinal
        else:
            end_ms = sub.end.ordinal
        
        max_duration_ms = int((end_ms - start_ms) * SPEED_BUFFER)
        
        # 生成語音
        temp_file = TEMP_DIR / f"segment_{i:04d}.mp3"
        communicate = edge_tts.Communicate(sub.text, VOICE)
        await communicate.save(str(temp_file))
        
        # 載入並調整速度
        audio = AudioSegment.from_file(temp_file)
        actual_duration_ms = len(audio)
        
        if actual_duration_ms > max_duration_ms:
            speedup_ratio = actual_duration_ms / max_duration_ms
            audio = audio.speedup(playback_speed=speedup_ratio)
            print(f"[{i+1}/{len(subs)}] 加速 {speedup_ratio:.2f}x: {sub.text[:20]}...")
        else:
            print(f"[{i+1}/{len(subs)}] 正常速度: {sub.text[:20]}...")
        
        audio_segments.append({
            'start_ms': start_ms,
            'audio': audio
        })
    
    # 組裝音軌
    total_duration_ms = subs[-1].end.ordinal
    final_audio = AudioSegment.silent(duration=total_duration_ms)
    
    for seg in audio_segments:
        final_audio = final_audio.overlay(seg['audio'], position=seg['start_ms'])
    
    final_audio.export(OUTPUT_FILE, format="mp3")
    
    # 清理臨時檔案
    for f in TEMP_DIR.glob("*.mp3"):
        f.unlink()
    TEMP_DIR.rmdir()
    
    print(f"\n✓ 已生成: {OUTPUT_FILE}")

if __name__ == "__main__":
    asyncio.run(generate_timed_audio())