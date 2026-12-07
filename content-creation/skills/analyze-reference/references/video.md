# Seeing a reference video

You read images, so turn each video into measurements plus contact sheets. Use small tiles: each sheet costs about the same tokens whatever its pixel size.

```sh
# duration, size, fps
ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate -of json refs/X.mp4

# cut times (scene score > 0.3)
ffmpeg -i refs/X.mp4 -vf "select='gt(scene,0.3)',metadata=print:file=analysis/X.cuts.txt" -an -f null -

# hook sheet: 4 fps over the first 3 s
ffmpeg -t 3 -i refs/X.mp4 -vf "fps=4,scale=240:-2,tile=4x3" -frames:v 1 analysis/X.hook.png

# body sheets: 1 fps, timestamped, 16 per sheet
ffmpeg -ss 3 -i refs/X.mp4 -vf "fps=1,scale=240:-2,drawtext=text='%{pts\:hms}':x=4:y=4:fontsize=14:fontcolor=white:box=1:boxcolor=black@0.6,tile=4x4" analysis/X.sheet-%02d.png

# transcript with word timing (check the CLI's --help for flags)
ffmpeg -i refs/X.mp4 -vn -ac 1 -ar 16000 analysis/X.wav
npx hyperframes transcribe analysis/X.wav
```

Median cut length comes from the differences between consecutive cut times. When the median is under 1 s, raise the hook sheet to 8 fps: the hook is where the concept is densest.
