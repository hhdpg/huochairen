import json, pathlib, subprocess, sys
p=pathlib.Path('/Users/xie_cd/workproject/huochairen/tenbagger/project')
p.joinpath('project.json').write_text(json.dumps({"style":"B6","renderer":"b6-studio-62","ratio":"9:16","width":1080,"height":1920,"duration":0,"story":"story.txt","scene":"shots.json","captions":"captions.json","voice":{"path":"mix.wav"},"formats":{"9:16":"shots.json"}},indent=2))
p.joinpath('shots.json').write_text('{"tracks":{},"shots":[]}')
for n in ['probe-times.txt','mix.wav','sound-events.json']:
    (p/n).unlink(missing_ok=True)
    (p/n).unlink() if n=='sound-events.json' and (p/n).is_symlink() else None
import shutil
if (p/'frames').exists(): shutil.rmtree(p/'frames')
