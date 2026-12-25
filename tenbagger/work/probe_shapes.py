import json, pathlib, wave
proj=pathlib.Path('scratch2')
proj=pathlib.Path('scratch')
proj.joinpath('project.json').write_text(json.dumps({"style":"B6","renderer":"b6-studio-62","ratio":"9:16","width":1080,"height":1920,"duration":6,"story":"story.txt","scene":"shots.json","captions":"captions.json","voice":{"path":"mix.wav"},"formats":{"9:16":"shots.json"}}))
def cam(aim, span, dist=5, el=0.12, az=0):
    return {"aim":aim,"distance":dist,"azimuth":az,"elevation":el,"span":span,"blur":0.014,"light":1,"roll":0,"focus":0,"shadow":12}
shots=[]
# shot0 shapes
shots.append({"start":0,"beat":"shapes","set":"sky","camera":cam([0,0,1.2],4.0),
 "objects":[
  {"shape":"box","at":[-1.1,0.3,0.2],"size":[0.5,0.4,0.4],"color":"#ff6035","material":"cel"},
  {"shape":"ball","at":[-0.4,0.3,0.25],"size":[0.2,0.2,0.2],"color":"#ffcc00","material":"glow"},
  {"shape":"cylinder","at":[0.1,0.3,0.0],"end":[0.1,0.3,0.8],"size":[0.12,0.12,0.01],"color":"#33aaff","material":"cel"},
  {"shape":"line","at":[0.4,0.3,0.1],"end":[0.9,0.3,0.9],"size":[0.05,0.01,0.01],"color":"#111111"},
  {"shape":"curve","at":[0.3,0.2,1.3],"via":[0.8,0.2,1.9],"end":[1.3,0.2,1.3],"size":[0.05,0.01,0.01],"color":"#22cc66"},
  {"shape":"triangle","at":[-0.9,0.3,1.2],"via":[-0.6,0.3,1.8],"end":[-0.3,0.3,1.2],"color":"#ff3366"},
  {"shape":"stone","at":[0.9,0.6,0.2],"size":[0.3,0.3,0.3],"color":"#999999"},
  {"shape":"box","at":[0,1.6,0],"size":[4,0.2,3],"color":"#333844","material":"wood"},
 ]})
shots.append({"start":1,"beat":"mats","set":"sky","camera":cam([0,0,1.2],4.0),
 "objects":[
  {"shape":"ball","at":[-1.4,0.3,1.4],"size":[0.22,0.22,0.22],"color":"#ff5555","material":"ink"},
  {"shape":"ball","at":[-0.9,0.3,1.4],"size":[0.22,0.22,0.22],"color":"#ffaa33","material":"gold"},
  {"shape":"ball","at":[-0.4,0.3,1.4],"size":[0.22,0.22,0.22],"color":"#aaaaaa","material":"steel"},
  {"shape":"ball","at":[0.1,0.3,1.4],"size":[0.22,0.22,0.22],"color":"#9a6b3f","material":"wood"},
  {"shape":"ball","at":[0.6,0.3,1.4],"size":[0.22,0.22,0.22],"color":"#ffffff","material":"paper"},
  {"shape":"ball","at":[1.1,0.3,1.4],"size":[0.22,0.22,0.22],"color":"#33cc99","material":"glow"},
  {"shape":"ball","at":[-1.4,0.3,0.9],"size":[0.22,0.22,0.22],"color":"#44aaff","material":"glass"},
  {"shape":"ball","at":[-0.9,0.3,0.9],"size":[0.22,0.22,0.22],"color":"#66bb44","material":"leaf"},
  {"shape":"ball","at":[-0.4,0.3,0.9],"size":[0.22,0.22,0.22],"color":"#dd4455","material":"thread"},
  {"shape":"ball","at":[0.1,0.3,0.9],"size":[0.22,0.22,0.22],"color":"#ffffff","material":"face"},
 ]})
shots.append({"start":2,"beat":"street low","set":"street","camera":cam([0,14,0.6],6.0,dist=6,el=0.12),
 "objects":[{"actor":"edd","at":[0,14,0.79],"face":"grin"}]})
shots.append({"start":3,"beat":"street close","set":"street","camera":cam([0,14,1.5],2.0,dist=3.4,el=0.05),
 "objects":[{"actor":"edd","at":[0,14,0.79],"face":"grin"}]})
shots.append({"start":4,"beat":"sea","set":"sea","camera":cam([0,0,1.2],4.6,dist=6,el=0.12),
 "objects":[{"actor":"edd","at":[0,0,0.95],"face":"grin"}]})
shots.append({"start":5,"beat":"sea dock","set":"sea","camera":cam([0,-14,1.4],4.6,dist=6,el=0.12),
 "objects":[{"actor":"edd","at":[0,-14,0.95],"face":"grin"}]})
proj.joinpath('shots.json').write_text(json.dumps({"tracks":{},"shots":shots}))
w=wave.open(str(proj/'mix.wav'),'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000)
w.writeframes(b'\x00\x00'*(48000*6)); w.close()
proj.joinpath('story.txt').write_text('测试片段\n'); proj.joinpath('captions.json').write_text('[{"start":0,"end":1,"text":"测试片段"}]')
proj.joinpath('words.json').write_text(json.dumps([{"word":c,"start":i*0.05,"end":i*0.05+0.04} for i,c in enumerate("测试片段")],ensure_ascii=False))
