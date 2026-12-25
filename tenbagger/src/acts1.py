"""Act 1: 老周, 攒了十年, 听人炒股, 全转进股市."""

from stage import blink, ground, hold, key, lin, move, travel
from props import warm_room, table, phone, INK, GOLD, CREAM, WHITE


def swing(t0, t1, step, amp=0.85):
    pts, t, v = [], t0, amp
    while t <= t1 + 1e-6:
        pts.append(round(t, 3))
        pts.append(v)
        v = -v
        t += step
    return key(*pts)


def act1(s):
    # ---------- S1 0.00-3.15 street: walks to the factory ----------
    s.clear()
    s.world = 'street'
    pos = s.track('wpos', lin(0, ground(0, 15.65), 1.5, ground(0, 14.85), 3.15, ground(0, 13.95)))
    ph = s.track('wphase', swing(0.02, 3.2, 0.23))
    s.actor('edd', pos, hold(0, 'smile', 1.15, 'flat', 2.35, 'smile', 2.75, 'idea'),
            stride=0.105, phase=ph,
            lean=key(0, 0.10, 1.4, 0.08, 2.5, 0.04, 3.15, 0.05),
            look=key(0, 0.04, 1.2, 0.0, 2.4, 0.16, 2.95, 0.05),
            gaze=key(0, 0.0, 2.6, -0.05), blink=blink(1.45, 2.35))
    c = travel((0.0, ground(0, 15.15, 1.02), 5.4, 6.2, 0.10, 0.12),
               (1.5, ground(0, 14.45, 1.02), 3.9, 5.3, 0.04, 0.10),
               (3.15, ground(0, 13.95, 1.02), 2.85, 4.5, 0.0, 0.065), ease='smooth')
    s.shot(0.0, '老周 walks down the street to work', **c)
    s.mark(1.5, 3.05)

    # ---------- S2 3.15-5.60 warm room: ten years -> a coin stack ----------
    s.clear()
    s.world = 'sky'
    warm_room(s)
    table(s, x=0.10, y=0.86, w=1.7, d=0.8)
    s.box([0.58, 0.84, 0.60], [0.40, 0.28, 0.055], 'b3392f', 'cel')
    s.box([0.58, 0.84, 0.632], [0.37, 0.26, 0.012], 'fff4d6', 'paper')
    zt = 0.61
    for i in range(8):
        s.rod([0.10, 0.86, zt + i * 0.052], [0.10, 0.86, zt + i * 0.052 + 0.044], 0.165, GOLD, 'gold',
              **{"from": 3.32 + i * 0.08, "until": 5.62})
    for i in range(8, 19):
        s.rod([0.10, 0.86, zt + i * 0.052], [0.10, 0.86, zt + i * 0.052 + 0.044], 0.165, GOLD, 'gold',
              **{"from": 4.26 + (i - 8) * 0.048, "until": 5.62})
    s.ball([0.10, 0.86, zt + 19 * 0.052 + 0.06], [0.22, 0.22, 0.06], 'fff0a0', 'glow',
           **{"from": 4.98, "until": 5.62})
    ih = s.track('ivyhand', key(3.15, [-0.30, 1.02, 1.02], 3.42, [0.10, 0.82, 1.16],
                                3.78, [0.10, 0.82, 1.12], 4.05, [-0.30, 1.0, 0.95]))
    s.actor('ivy', [-0.42, 1.56, 0], hold(3.15, 'smile', 4.15, 'grin', 5.0, 'laugh'),
            right=ih, look=key(3.15, 0.42, 4.2, 0.25, 5.4, 0.12),
            gaze=key(3.15, -0.28, 4.2, -0.18), lean=key(3.15, 0.04, 4.6, 0.1),
            blink=blink(3.75, 4.9))
    s.actor('edd', [0.82, 1.46, 0], hold(3.15, 'smile', 4.55, 'proud', 5.1, 'grin'),
            look=key(3.15, -0.25, 4.2, -0.35, 5.3, -0.2), gaze=key(3.15, -0.1, 4.3, -0.3),
            lean=key(3.15, 0.02, 4.8, 0.12), blink=blink(3.9, 5.05))
    c = travel((3.15, [0.15, 1.15, 1.04], 3.6, 5.0, 0.0, 0.10),
               (4.3, [0.15, 0.95, 0.96], 2.9, 4.4, 0.02, 0.16),
               (5.60, [0.15, 0.86, 1.02], 2.35, 4.0, 0.04, 0.20), ease='smooth')
    s.shot(3.15, '攒了十年 存下十万块: ivy stacks coins', **c)
    s.mark(3.4, 4.3, 4.98, 5.45)

    # ---------- S3 5.60-9.35 garden: 王叔 shows the market, money moves in ----------
    s.clear()
    s.world = 'garden'
    bh = s.track('bh', key(5.60, [-0.42, 0.10, 0.96], 6.15, [-0.20, 0.04, 1.30],
                           7.05, [-0.20, 0.04, 1.32], 8.0, [-0.34, 0.14, 0.98]))
    eh = s.track('eh', key(5.60, [0.98, 0.12, 0.92], 7.45, [0.98, 0.12, 0.92],
                           7.95, [0.78, 0.0, 1.22], 9.35, [0.78, 0.0, 1.22]))
    s.actor('bruno', [-0.72, 0.22, 0], hold(5.60, 'sly', 6.25, 'grin', 6.95, 'laugh', 7.5, 'smile'),
            right=bh, look=key(5.6, 0.55, 6.4, 0.42, 7.4, 0.5, 8.0, 0.25),
            gaze=key(5.6, 0.05, 6.8, 0.0), lean=key(5.6, 0.08, 6.6, 0.16, 8.0, 0.05),
            blink=blink(6.55, 7.85))
    s.actor('edd', [0.50, 0.32, 0], hold(5.60, 'doubt', 6.80, 'idea', 7.60, 'sly', 8.40, 'grin', 8.95, 'proud'),
            right=eh, look=key(5.6, -0.5, 6.8, -0.42, 7.45, -0.2, 8.0, 0.28),
            gaze=key(5.6, 0.1, 7.4, -0.1, 8.0, -0.25), lean=key(5.6, 0.02, 7.0, 0.12, 8.0, -0.02),
            blink=blink(6.6, 7.7, 8.55))
    # 王叔's phone: red screen with a little rising gold arrow
    phone(s, bh, 'ff5a4a', 1.0, off=(0.02, -0.05, 0.16), **{"from": 5.70, "until": 8.05})
    s.tri([-0.15, 0.24, 1.28], [-0.15, 0.24, 1.52], [-0.27, 0.24, 1.30], 'ffe27a',
          **{"from": 6.28, "until": 8.0})
    phone(s, eh, '39d98a', 1.0, off=(0.02, -0.05, 0.18), **{"from": 7.55, "until": 9.35})
    # side table with savings, then coins fly into the phone
    table(s, x=1.42, y=0.55, w=0.58, d=0.5, top=0.50, color='8a5a3a')
    for i in range(7):
        z = 0.52 + i * 0.052
        t0 = 8.12 + i * 0.04
        s.ball(key(t0, [1.42, 0.55, z + 0.022], t0 + 0.26, [1.10, 0.24, z / 2 + 1.16], t0 + 0.52, [0.92, 0.0, 1.30 + i * 0.01]),
               [0.12, 0.12, 0.038], GOLD, 'gold', **{"from": t0, "until": t0 + 0.56})
        s.ball([1.42, 0.55, z + 0.022], [0.115, 0.115, 0.036], GOLD, 'gold', until=t0)
    c = travel((5.60, [0.0, 1.0, 1.10], 4.2, 5.2, 0.0, 0.10),
               (7.45, [0.10, 0.9, 1.12], 3.6, 4.8, 0.04, 0.09),
               (9.35, [0.45, 0.6, 1.16], 2.3, 3.8, 0.14, 0.08), ease='smooth')
    s.shot(5.60, '王叔 shows a glowing phone; 老周 sees his chance', **c)
    s.mark(6.28, 7.55, 8.15, 8.62, 8.95)
