ffmpeg -i video.webm -i output.mp3 -map 0:v:0 -map 1:a:0 -c:v copy -c:a libopus -shortest output.webm
