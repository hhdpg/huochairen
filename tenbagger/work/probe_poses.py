import json, pathlib, wave
proj=pathlib.Path('scratch2')
D=6
proj.joinpath('project.json').write_text(json.dumps({"style":"B6","renderer":"b6-studio-62","ratio":"9:16","width":1080,"height":1920,"duration":D,"story":"story.txt","scene":"shots.json","captions":"captions.json","voice":{"path":"mix.wav"},"formats":{"9:16":"shots.json"}}))
def cam(aim, span, dist=5.5, el=0.1, az=0):
    return {"aim":aim,"distance":dist,"azimuth":az,"elevation":el,"span":span,"blur":0.014,"light":1,"roll":0,"focus":0,"shadow":12}
shots=[]
# 0 stand
shots.append({"start":0,"beat":"stand","set":"garden","camera":cam([0,0,1.0],3.2),"objects":[{"actor":"edd","at":[0,0,0],"face":"smile"}]})
# 1 walk: stride with phase
shots.append({"start":1,"beat":"walk","set":"garden","camera":cam([0.2,0,1.0],3.2),"objects":[{"actor":"edd","at":[0.2,0,0],"face":"smile","stride":0.12,"phase":0.8}]})
# 2 crouch & head down
shots.append({"start":2,"beat":"crouch","set":"sea","camera":cam([0,0,1.0],3.4,dist=5.2,el=0.08),"objects":[{"actor":"edd","at":[0,0,0.95],"face":"flat","bend":0.42,"lean":0.22,"tilt":0.25,"look":0.0,"gaze":-0.8,"size":1.0}]})
# 3 hands to face / cover (cry)
shots.append({"start":3,"beat":"cover face","set":"garden","camera":cam([0,0,1.25],1.9,dist=3.2,el=0.05),"objects":[
 {"actor":"edd","at":[0,0,0],"face":"strain","bend":0.08,"lean":0.05,"tilt":0.12,"left":[-0.2,-0.25,1.42],"right":[0.2,-0.25,1.42]}]})
# 4 holding phone and looking down at it
shots.append({"start":4,"beat":"phone","set":"sky","camera":cam([0,0,1.2],2.2,dist=3.4,el=0.05),"objects":[
 {"shape":"box","at":[0,0.9,0.02],"size":[4,1.2,0.2],"color":"#333844","material":"wood"},
 {"shape":"box","at":[0,2.2,1.2],"size":[4,0.2,2.6],"color":"#22283a","material":"wood"},
 {"actor":"edd","at":[0,0.9,0.12],"face":"smile","right":[0.22,0.72,1.18],"look":0.25,"gaze":-0.5},
 {"shape":"box","at":[0.24,0.72,1.22],"size":[0.3,0.05,0.52],"color":"#101827","material":"cel"},
 {"shape":"box","at":[0.24,0.69,1.22],"size":[0.25,0.01,0.46],"color":"#39d98a","material":"glow"}]})
# 5 candle chart in sky room
shots.append({"start":5,"beat":"chart","set":"sky","camera":cam([0,0,1.4],3.6,dist=5,el=0.1),"objects":[
 {"shape":"box","at":[0,0.9,0.02],"size":[4,1.2,0.2],"color":"#333844","material":"wood"},
 {"shape":"box","at":[0,2.2,1.2],"size":[4,0.2,2.6],"color":"#22283a","material":"wood"},
 {"shape":"box","at":[-0.6,1.0,1.2],"size":[0.38,0.12,1.2],"color":"#ff4d3a","material":"glow"},
 {"shape":"line","at":[-0.6,0.8,2.4],"end":[-0.6,0.8,2.9],"size":[0.06,0.01,0.01],"color":"#ff4d3a"},
 {"shape":"box","at":[0.1,1.0,0.8],"size":[0.38,0.12,0.8],"color":"#22c55e","material":"glow"},
 {"shape":"box","at":[0.8,1.0,1.9],"size":[0.38,0.12,1.6],"color":"#ff4d3a","material":"glow"},
 {"actor":"edd","at":[0,0.2,0.12],"face":"gasp","look":-0.2,"gaze":0.4,"right":[0.45,0.35,1.5]}]})
proj.joinpath('shots.json').write_text(json.dumps({"tracks":{},"shots":shots}))
w=wave.open(str(proj/'mix.wav'),'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000)
w.writeframes(b'\x00\x00'*(48000*D)); w.close()
proj.joinpath('story.txt').write_text('测试片段\n'); proj.joinpath('captions.json').write_text('[{"start":0,"end":1,"text":"测试片段"}]')
proj.joinpath('words.json').write_text(json.dumps([{"word":c,"start":i*0.05,"end":i*0.05+0.04} for i,c in enumerate("测试片段")],ensure_ascii=False))
