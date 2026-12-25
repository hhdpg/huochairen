"""Reusable set pieces for 《十倍》 (B6 Studio 62 data only)."""
from stage import key, hold, lin, move, blink

INK = '241b32'
CREAM = 'fff4d3'
GOLD = 'ffbb19'
WHITE = 'fffdfa'


def warm_room(scene, wall='e8cfa4', floor='7a4a2e', back=3.1):
    scene.box([0, 1.6, -0.09], [7.0, 4.6, 0.18], floor, 'wood')
    scene.box([0, back, 2.0], [7.0, 0.2, 4.4], wall, 'paper')
    scene.box([-2.0, 1.4, 2.0], [0.2, 3.8, 4.2], 'd9b98a', 'paper')
    scene.box([2.0, 1.4, 2.0], [0.2, 3.8, 4.2], 'd9b98a', 'paper')


def table(scene, x=0.15, y=0.82, w=1.5, d=0.78, top=0.56, color='8a5a3a'):
    scene.box([x, y, top], [w, d, 0.08], color, 'wood')
    for dx in (-w * 0.42, w * 0.42):
        for dy in (-d * 0.36, d * 0.36):
            scene.rod([x + dx, y + dy, 0], [x + dx, y + dy, top - 0.04], 0.055, '6a4028', 'wood')


def dark_board(scene, y=2.9, board_y=2.78, zc=1.97):
    scene.box([0, 1.8, -0.09], [7.6, 4.8, 0.18], '101827', 'cel')
    scene.box([0, 3.15, 2.0], [7.6, 0.2, 4.4], '0b1322', 'cel')
    scene.box([-2.3, 1.5, 2.0], [0.2, 3.6, 4.2], '0e1626', 'cel')
    scene.box([2.3, 1.5, 2.0], [0.2, 3.6, 4.2], '0e1626', 'cel')
    scene.box([0, y + 0.08, zc], [3.5, 0.06, 2.05], '4a3320', 'wood')
    scene.box([0, y, zc], [3.32, 0.06, 1.9], '16223c', 'cel')
    # faint grid lines
    for i in (-1, 0, 1):
        scene.box([i * 0.85, y - 0.036, zc], [0.018, 0.02, 1.8], '22345a', 'cel')
    for k in range(4):
        scene.box([0, y - 0.036, zc - 0.72 + k * 0.48], [3.24, 0.02, 0.014], '22345a', 'cel')
    return y - 0.08


def candle(scene, x, h, zbase=1.1, color='ff5a4a', y=2.6, w=0.19, at=None, **kw):
    """Candle body from zbase to zbase+h, on the board plane."""
    z = at or zbase + h / 2.0
    scene.box([x, y, z], [w, 0.07, h], color, 'glow', **kw)
    scene.box([x, y, z + h / 2.0 + 0.1], [0.035, 0.05, 0.18], color, 'glow', **kw)


def coin(scene, at, r=0.14, c=GOLD, m='gold', **kw):
    return scene.ball(at, [r, r * 0.82, r * 0.30], c, m, **kw)


def phone(scene, hand, screen='3ddc84', size=1.0, tilt=-0.2, yaw=0.2, **kw):
    """Phone held in a hand track; offsets are relative to the hand."""
    off = kw.pop('off', (0.02, -0.05, 0.20))
    body = move(hand, off[0], off[1], off[2])
    scene.box(body, [0.30 * size, 0.045, 0.52 * size], '101827', 'cel', tilt=tilt, yaw=yaw, **kw)
    scr = move(hand, off[0], off[1] - 0.028 * size, off[2])
    scene.box(scr, [0.245 * size, 0.012 * size, 0.43 * size], screen, 'glow', tilt=tilt, yaw=yaw, **kw)
    return body, scr


def warning_sign(scene, at, size=1.0, **kw):
    scene.tri(move(at, 0, 0.02, 0.0), move(at, 0, 0.02, 0.62 * size), move(at, 0.0, 0.0, 0), '241b32', **kw)
    x, y, z = at[0], at[1], at[2]
    s = size
    scene.tri([x - .60 * s, y, z], [x, y, z + 1.06 * s], [x + .60 * s, y, z], 'ffcc00', **kw)
    scene.box([x, y - 0.03, z + 0.50 * s], [0.13 * s, 0.05, 0.46 * s], INK, **kw)
    scene.ball([x, y - 0.03, z + 0.20 * s], [0.085 * s, 0.045, 0.085 * s], INK, **kw)


def jitter(base, t0, dur, amp=0.10, n=7, axis=(1, 0, 1)):
    """Short decaying camera shake around a base aim vector, starting at t0."""
    import math
    pts = []
    for i in range(n + 1):
        r = i / n
        t = t0 + dur * r
        env = (1 - r) ** 2 * amp
        dx = math.sin(i * 2.7 + 0.4) * env * axis[0]
        dz = math.cos(i * 3.1 + 0.9) * env * axis[2]
        pts.extend([round(t, 3), [base[0] + dx, base[1], base[2] + dz]])
    return key(*pts, e='linear')
