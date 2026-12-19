#!/bin/bash
# render_all.sh <clip name> : draws every scene not yet finished (resumable), then joins + sound + captions, then upscales
E=${ENGINE:-$HOME/town-story-engine}
NAME=$1; C=$E/bounce/clips/$NAME
cd $E
TODO=$(python3 - "$C" <<'PY'
import importlib.util, os, sys, glob
c = sys.argv[1]
spec = importlib.util.spec_from_file_location("story", os.path.join(c, "story.py")); s = importlib.util.module_from_spec(spec); spec.loader.exec_module(s)
todo = []
for i, seg in enumerate(s.SEGMENTS):
    f0, f1 = s.frames_of(seg[1], seg[2])
    n = len(glob.glob(os.path.join(c, "segs", str(i), "frames", "*.png")))
    if n < f1 - f0 or not os.path.exists(os.path.join(c, "segs", str(i), "bake.json")):
        todo.append(str(i))
print(",".join(todo))
PY
)
echo "[$(date +%T)] $NAME scenes to draw: ${TODO:-none}"
if [ -n "$TODO" ]; then
  python3 bounce/tools/story_render.py $C --res 540x960 --samples 8 --jobs 2 --segs $TODO 2>&1 | grep -E "segment|Error|error" | grep -v "^EGL"
fi
echo "[$(date +%T)] joining"
python3 bounce/tools/story_render.py $C --res 540x960 --only-post 2>&1 | tail -3
ffmpeg -v error -y -i $C/out.mp4 -vf "scale=1080:1920:flags=lanczos" -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -c:a copy $C/out_1080.mp4 && echo "[$(date +%T)] FINISHED $C/out_1080.mp4"
