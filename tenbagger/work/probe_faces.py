import json, pathlib, wave
proj=pathlib.Path('scratch2')
proj.joinpath('project.json').write_text(json.dumps({"style":"B6","renderer":"b6-studio-62","ratio":"9:16","width":1080,"height":1920,"duration":15,"story":"story.txt","scene":"shots.json","captions":"captions.json","voice":{"path":"mix.wav"},"formats":{"9:16":"shots.json"}}))
faces='caught doubt dry flat gasp grin idea laugh proud sly smile strain teeth tip wink'.split()
shots=[]
for i in range(15):
    shots.append({"start":i,"beat":"face "+faces[i],"set":"garden","camera":{"aim":[0,0,1.15],"distance":3.2,"azimuth":0,"elevation":0.06,"span":1.7,"blur":0.014,"light":1,"roll":0,"focus":0,"shadow":12},
      "objects":[{"actor":"edd","at":[0,0,0],"face":faces[i],"size":1.0,"look":0.0,"gaze":0.0}]})
proj.joinpath('shots.json').write_text(json.dumps({"tracks":{},"shots":shots}))
w=wave.open(str(proj/'mix.wav'),'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000)
w.writeframes(b'\x00\x00'*(48000*15)); w.close()
proj.joinpath('story.txt').write_text('测试片段\n'); proj.joinpath('captions.json').write_text('[]')
proj.joinpath('words.json').write_text('[]')
