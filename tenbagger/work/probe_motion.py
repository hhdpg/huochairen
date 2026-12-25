import json, pathlib, wave
sys_path = 'src'
import sys; sys.path.insert(0,'src')
from stage import Stage, key, hold, lin, move, blink, ground

scene = Stage('street', 6, primary='9:16')
# shot 1: walking toward camera along street
scene.world='street'
# track for edd position walking from y=15.6 to 14.2 over 0..2s
wx = scene.track('wx', key(0, 0.0, 2.0, 0.0, 2.2, 0.0))
wy = scene.track('wy', key(0, 15.6, 2.0, 14.2))
wpos = scene.track('wpos', key(0, ground(0,15.6), 1.0, ground(0,14.9), 2.0, ground(0,14.2)))
wpos2 = scene.track('wpos2', [0,0,0])
phase = scene.track('phase', hold(0, 0, 0.25, 1, 0.5, 0, 0.75, 1, 1.0, 0, 1.25, 1, 1.5, 0, 1.75, 1, 2.0, 0))
scene.actor('edd', '@wpos', hold(0,'smile', 0.9,'grin',1.5,'proud'), stride=0.11, phase='@phase', look=0.2, gaze=0.1)
scene.shot(0, 'walk toward camera', ground(0,14.9,1.1), 2.0, 4.6, 0.0, 0.10)
# shot 2: crouch on sea dock
scene.clear(); scene.world='sea'
scene.actor('edd', [0,0,0.95], hold(2.0,'flat'), bend=key(2.0,0.1, 2.4,0.42), lean=key(2.0,0.05, 2.4,0.28), tilt=0.2, gaze=-0.7, look=0.0)
scene.shot(2.0, 'crouch', [0,0,1.05], 2.6, 4.4, 0.0, 0.08)
# shot 3: hold phone
scene.clear(); scene.world='garden'
hand = scene.track('hand', key(3.0,[0.25,-0.18,1.25], 3.5,[0.22,-0.15,1.35], 4.0,[0.24,-0.16,1.28]))
scene.actor('edd', [0,0,0], hold(3.0,'smile', 3.4,'gasp'), right=hand, look=0.3, gaze=-0.4)
scene.box(move(hand, 0.0, -0.02, 0.12), [0.30,0.05,0.52], '101827', yaw=0.15, tilt=-0.25)
scene.box(move(hand, 0.0, -0.045, 0.12), [0.25,0.012,0.46], '39d98a', 'glow', yaw=0.15, tilt=-0.25)
scene.shot(3.0, 'phone hold', [0.15,0,1.25], 1.7, 3.0, 0.0, 0.06)
# shot 4: crying face with tears
scene.clear(); scene.world='sky'
scene.actor('edd', [0,0,0], hold(4.5,'strain', 5.2,'laugh', 5.6,'strain'), tilt=0.12, gaze=-0.2)
for i,(dx,dz) in enumerate([(-0.16,0.30),(0.16,0.30)]):
    scene.ball(key(4.7,[dx,0.02,1.32], 5.4,[dx,0.02,1.05]), 0.045, '7fd7ff', 'glow', **{'from':4.7,'until':5.45})
scene.shot(4.5, 'tears', [0,0,1.25], 1.35, 2.6, 0.0, 0.04)
scene.mark(1.0, 2.2, 3.3, 4.4, 5.3)
scene.write('scratch3')
