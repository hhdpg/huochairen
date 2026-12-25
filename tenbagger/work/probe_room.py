import sys
sys.path.insert(0, '/Users/xie_cd/workproject/huochairen/tenbagger/src')
from stage import Stage, key, hold, lin, move, blink, ground
import os
os.chdir('/Users/xie_cd/workproject/huochairen/tenbagger')

scene = Stage('sky', 9, primary='9:16')


def room(wall='f0d9b0', floor='7a4a2e', w=8, h=4.6, y=2.4, dark=False):
    scene.box([0, y, 2.0], [w, 0.2, h], wall if not dark else '141c2e', 'paper' if not dark else 'cel')
    scene.box([0, 0, -0.12], [w, 6, 0.2], floor if not dark else '131a2a', 'wood' if not dark else 'cel')


# shot 0: warm room
room()
scene.box([0, 1.2, 0.8], [1.8, 0.9, 0.14], '8a5a3a', 'wood')
for x in [-0.7, 0.7]:
    scene.rod([x, 1.2, 0.0], [x, 1.2, 0.74], 0.06, '6a4028', 'wood')
scene.box([0.05, 1.2, 0.92], [0.5, 0.62, 0.08], 'c0392b', 'paper')
scene.box([0.05, 1.16, 0.92], [0.42, 0.62, 0.02], 'fff4d6', 'paper')
scene.box([-1.5, 2.33, 1.9], [1.5, 0.12, 1.5], '9fd8ff', 'glow')
scene.box([-1.5, 2.36, 1.9], [0.08, 0.12, 1.5], 'fffdf0', 'wood')
scene.box([-1.5, 2.36, 1.9], [1.5, 0.12, 0.08], 'fffdf0', 'wood')
scene.actor('ivy', [-0.85, -0.2, 0], hold(0, 'teeth'), lean=0.1, look=0.5, gaze=-0.2)
scene.actor('edd', [0.85, -0.1, 0], hold(0, 'caught'), lean=key(0, 0.12, 0.4, -0.14, 0.9, -0.06), look=-0.3, gaze=0.12)
scene.shot(0, 'room', [0, 0.4, 1.15], 3.4, 4.8, 0.0, 0.10)
# shot 1: dark chart room
scene.clear()
room('141c2e', '131a2a', 8, 4.6, 2.4, True)
scene.box([0, 2.25, 2.0], [3.6, 0.12, 2.4], '0e1730', 'cel')
scene.box([0, 2.32, 1.35], [3.4, 0.1, 0.9], '1b2a4a', 'cel')
for i, (x, zt, h, c) in enumerate([(-1.1, 0.9, 0.7, 'ff4d4a'), (-0.55, 1.05, 1.0, 'ff4d4a'), (0.0, 1.25, 1.3, '22c55e'), (0.55, 1.1, 0.9, '22c55e'), (1.1, 0.85, 0.6, 'ff4d4a')]):
    scene.box([x, 2.35, zt], [0.18, 0.1, h], c, 'glow')
scene.box([0, 1.9, 0.05], [2.6, 0.9, 0.12], '2a1720', 'wood')
scene.actor('edd', [0, -0.2, 0], hold(1, 'gasp'), look=0.0, gaze=0.3, right=[0.5, 0.18, 1.05])
scene.shot(1, 'chart room', [0, 0.4, 1.5], 3.2, 4.6, 0.0, 0.10)
# shot 2: gold coins stack on table in garden
scene.clear()
scene.world = 'garden'
scene.box([0.9, 0.5, 0.55], [1.2, 0.8, 0.12], '8a5a3a', 'wood')
for x in [0.45, 1.35]:
    scene.rod([x, 0.5, 0.0], [x, 0.5, 0.5], 0.05, '6a4028', 'wood')
for i in range(12):
    scene.rod([0.9, 0.5, 0.65 + i * 0.055], [0.9, 0.5, 0.695 + i * 0.055], 0.26, 'ffbb19', 'gold')
scene.actor('edd', [0.0, 0.2, 0], hold(2, 'smile'), look=0.4, gaze=-0.1)
scene.shot(2, 'coin stack', [0.8, 0.5, 1.0], 1.8, 3.0, 0.25, 0.16)
# shot 3: sea crouch
scene.clear()
scene.world = 'sea'
scene.actor('edd', [0, 0, 0.95], hold(3, 'flat'), bend=key(3, 0.1, 3.5, 0.52), lean=key(3, 0.05, 3.5, 0.30), tilt=0.25, gaze=-0.8, look=0.0)
scene.shot(3, 'sea crouch', [0, 0, 0.95], 2.0, 3.4, 0.0, 0.06)
# shot 4: necklace
scene.clear()
scene.world = 'garden'
scene.actor('edd', [0, 0, 0], hold(4, 'proud'), look=0.2, gaze=-0.05, right=[0.32, -0.28, 1.2], left=[-0.3, -0.2, 1.05])
scene.ball([0.32, -0.28, 1.28], 0.06, 'ffbb19', 'gold')
scene.ball([0.24, -0.28, 1.22], 0.06, 'ffbb19', 'gold')
scene.ball([0.40, -0.28, 1.22], 0.06, 'ffbb19', 'gold')
scene.ball([0.32, -0.28, 1.16], 0.07, 'ff4d4a', 'glow')
scene.shot(4, 'necklace', [0.15, 0, 1.25], 1.6, 2.8, 0.0, 0.05)
# shot 5: notebook
scene.clear()
scene.world = 'sky'
room()
scene.box([0, 0.9, 0.62], [1.5, 0.9, 0.1], '8a5a3a', 'wood')
scene.box([0, 0.9, 0.71], [0.75, 0.55, 0.06], 'fff8e6', 'paper')
pen = scene.track('pen', key(5, [-0.28, 0.72, 0.86], 5.4, [0.05, 0.74, 0.86], 5.9, [-0.05, 0.72, 0.83]))
scene.rod(move(pen, 0, 0, 0.0), move(pen, -0.06, 0, 0.28), 0.03, 'ffbb19', 'cel')
scene.actor('edd', [0.9, 0.2, 0], hold(5, 'smile'), lean=key(5, 0.15, 5.4, 0.25, 5.9, 0.2), look=-0.6, gaze=0.4)
scene.shot(5, 'notebook', [0, 0.75, 0.95], 1.6, 3.0, 0.2, 0.35)
# shot 6: phone room
scene.clear()
scene.world = 'sky'
room()
scene.actor('edd', [0, -0.2, 0], hold(6, 'strain'), look=0.25, gaze=-0.3)
scene.shot(6, 'phone tremble', [0.15, 0, 1.28], 1.25, 2.5, 0.0, 0.06)
# shot 7: garden duo
scene.clear()
scene.world = 'garden'
scene.actor('edd', [0.4, 0.3, 0], hold(7, 'smile'))
scene.actor('ivy', [-0.55, 0.2, 0], hold(7, 'laugh'))
scene.shot(7, 'garden duo', [0, 0.2, 1.05], 2.6, 4.2, 0.0, 0.1)
# shot 8: warning sign
scene.clear()
scene.world = 'garden'
scene.tri([0, 1.0, 0.7], [0, 1.0, 1.9], [0.55, 1.0, 1.3], 'ffcc00')
scene.box([0, 1.0, 1.2], [0.1, 0.06, 0.45], '241b32')
scene.ball([0, 1.0, 1.0], 0.075, '241b32')
scene.shot(8, 'warning', [0, 0.2, 1.2], 2.2, 4.0, 0.0, 0.1)
scene.mark(0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5, 7.5, 8.5)
scene.write('/Users/xie_cd/workproject/huochairen/tenbagger/scratch4')
