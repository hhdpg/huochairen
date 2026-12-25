"""Original soundtrack for 《十倍》: sparse motif per act, market SFX, tears/chime."""

import math
import numpy as np

from sound import Mix

D = 60.0
SR = 48000


def build():
    mix = Mix(D, 731)
    tone, note, fx = mix.tone, mix.note, mix.mark

    # ---------------- Act 1 (0 - 9.35): careful, humble starting motif ----------------
    # gentle pulse in a minor pentatonic around D; sparse from 0 to 3.1
    for i, t in enumerate([0.12, 0.55, 1.0, 1.45, 1.95, 2.45, 2.85]):
        note(t, 50 if i % 2 == 0 else 57, 0.030, 0.62, "ping", 0.25 * math.sin(i))
    # warm home chords 3.15-5.6: coins ticking
    for i in range(8):
        t = 3.32 + i * 0.08
        note(t, 62 + [0, 4, 7, 12][i % 4], 0.022, 0.35, "ping", -0.3 + 0.08 * i)
        tone(t, 0.05, 1800 + i * 70, v=0.012, k="ping", pan=0.2)
    for i in range(11):
        t = 4.26 + i * 0.048
        note(t, 67 + [0, 5, 7, 12][i % 4], 0.024, 0.30, "ping", -0.2 + 0.04 * i)
        tone(t, 0.04, 2400 + i * 60, v=0.010, k="ping", pan=0.25)
    note(4.98, 74, 0.040, 0.6, "ping", 0.0)
    tone(4.98, 0.5, 1300, 2400, v=0.030, k="ping")
    # 王叔's pitch 5.6-9.35: cheery sly guitar-ish pluck
    for i, t in enumerate([5.7, 6.0, 6.28, 6.6, 6.95, 7.3, 7.6, 7.95, 8.2, 8.5, 8.85, 9.15]):
        note(t, [57, 62, 64, 69, 62, 64, 67, 69, 67, 64, 62, 57][i % 12], 0.034, 0.42, "ping", 0.32 * math.sin(i * 1.7))
    # coins pouring into the phone
    for i in range(7):
        t = 8.12 + i * 0.04
        tone(t + 0.5, 0.06, 2000 + i * 90, 3100, v=0.020, k="ping", pan=0.35)
    fx(8.95, "全仓 enter")

    # ---------------- Act 2 (9.35 - 18.42): greed builds, bright major ticks ----------------
    # 9.35-12.6: a lonely, slightly eerie drone under the pet-food bowl
    tone(9.35, 3.2, 73, 77, v=0.030, k="wind")
    for t in [9.6, 10.0, 10.4, 10.8, 11.15]:
        note(t, 57, 0.020, 0.5, "ping", -0.3)
    # 11.25 all-in slam + rising tick
    fx(11.25, "全仓押上")
    tone(11.23, 0.24, 180, 60, v=0.085, k="bass")
    for i in range(6):
        note(11.5 + i * 0.1, 62 + i * 2, 0.028, 0.25, "ping", 0.2)
    # 12.6-14.75: 两个涨停! rising run
    fx(12.86, "涨停一")
    tone(12.86, 0.20, 330, 990, v=0.060, k="ping")
    note(12.94, 64, 0.05, 0.3, "ping", 0.1)
    fx(13.34, "涨停二")
    tone(13.34, 0.22, 440, 1320, v=0.065, k="ping")
    for i in range(8):
        note(13.42 + i * 0.085, 64 + i * 2, 0.036, 0.4, "ping", -0.2 + i * 0.06)
    tone(13.5, 1.1, 140, 280, v=0.035, k="car")
    # 14.75-16.05: coin tower ticking up
    for i in range(16):
        t = 14.94 + i * 0.035
        tone(t, 0.05, 2400 + i * 45, v=0.016, k="ping", pan=-0.2 + 0.025 * i)
    tone(15.44, 0.42, 900, 1800, v=0.036, k="ping")
    # 16.05-18.42: gift + crown — sparkle and a cheeky fanfare
    for i in range(6):
        note(16.5 + i * 0.07, 72 + [0, 4, 7, 12, 16, 19][i], 0.028, 0.45, "ping", 0.3 * math.sin(i))
    for i, t in enumerate([17.8, 17.93, 18.06, 18.19]):
        note(t, [67, 71, 74, 79][i], 0.045, 0.30, "flute", 0.2)
    tone(18.24, 0.5, 1300, 2040, v=0.034, k="ping")
    fx(17.98, "股神 crown")

    # ---------------- Act 3 (18.42 - 33.4): the fall ----------------
    # 18.42-21.05: AI hype — a buzzing, glitchy build
    for i in range(9):
        t = 18.55 + i * 0.22
        note(t, 76 + (i % 3) * 3, 0.024, 0.14, "duck", 0.4 * math.sin(i * 2.1))
    tone(18.42, 2.6, 120, 460, v=0.026, k="car")
    fx(19.55, "老师喊单")
    for i in range(4):
        note(19.55 + i * 0.09, 88 - i * 2, 0.040, 0.18, "ping", 0.3)
    # 21.05-23.7: chasing + leverage: tension pulses rising
    for i in range(12):
        t = 21.1 + i * 0.2
        note(t, 50 + (i % 4) * 2, 0.040, 0.22, "bass", -0.15 + 0.03 * i)
        if i % 2:
            note(t, 64 + i, 0.024, 0.18, "duck", 0.3)
    fx(22.68, "借四万")
    tone(22.66, 0.20, 260, 120, v=0.075, k="bass")
    fx(22.86, "加杠杆")
    tone(22.86, 0.6, 620, 310, v=0.040, k="car")
    # 23.7-26.65: 三个跌停 — three heavy blows + sinking tone
    for i, t in enumerate([23.80, 24.46, 25.0]):
        fx(t, "跌停%d" % (i + 1))
        tone(t, 0.42, 120 - i * 18, 40, v=0.14, k="bass")
        tone(t, 0.20, 900 - i * 200, 110, v=0.045, k="ping")
    tone(24.7, 2.0, 60, 44, v=0.06, k="wind")
    # coins tipping
    for i in range(9):
        t = 25.3 + i * 0.035
        tone(t + 0.3, 0.05, 2200 + i * 120, 1500, v=0.018, k="ping", pan=0.3)
    fx(25.3, "腰斩")
    tone(25.3, 0.8, 520, 100, v=0.055, k="flute")
    # 26.65-28.8: silent sea night; slow swell
    tone(26.65, 2.2, 3700, v=0.026, k="wind")
    tone(26.9, 1.9, 62, 48, v=0.032, k="sea")
    for t in [27.1, 27.9, 28.5]:
        note(t, 45, 0.030, 1.1, "flute", -0.1)
    # 28.8-30.3: ledger smashed — sharp crash
    fx(29.2, "摔账本")
    tone(29.19, 0.26, 1800, 220, v=0.075, k="ping")
    tone(29.24, 0.5, 400, 90, v=0.060, k="bass")
    for i in range(5):
        tone(29.3 + i * 0.06, 0.09, 2600 - i * 250, v=0.026, k="wind", pan=-0.3 + 0.12 * i)
    # 30.3-33.4: 王叔's proverb — low steady bass pulse, two beats rising and falling
    for i, t in enumerate([30.35, 30.75, 31.09, 32.04]):
        note(t, 43 if i != 2 else 50, 0.050, 0.55, "bass", 0.1)
    tone(32.04, 1.3, 220, 70, v=0.035, k="car")
    for i, t in enumerate([32.2, 32.36, 32.52]):
        note(t, 50 - i * 3, 0.030, 0.30, "bass", 0.2)

    # ---------------- Act 4 (33.4 - 48.8): rebuild then triumph ----------------
    # 33.4-35.8: phone whoosh out, quiet
    tone(33.95, 0.6, 1200, 300, v=0.040, k="wind")
    fx(34.2, "退群")
    for i in range(4):
        note(34.5 + i * 0.12, 62 + i * 2, 0.024, 0.4, "ping", 0.3 - 0.1 * i)
    # 35.8-38.2: pen writing — quiet steady ticks
    for i in range(14):
        t = 36.08 + i * 0.09
        tone(t, 0.035, 3000, v=0.014, k="wind", pan=-0.2 + 0.03 * i)
    for t, m in [(36.2, 57), (36.7, 62), (37.2, 64), (37.55, 69)]:
        note(t, m, 0.030, 0.7, "flute", 0.1)
    note(37.68, 69, 0.038, 0.9, "flute", 0.15)
    fx(37.29, "写下为什么")
    # 38.2-42.9: growth! rising arpeggio, papers fluttering, tower ticking
    base = [62, 66, 69, 74, 78, 81]
    for i in range(26):
        t = 38.3 + i * 0.17
        note(t, base[i % 6] + (i // 6) * 2, 0.026, 0.42, "ping", 0.35 * math.sin(i * 1.3))
    for i in range(8):
        t = 39.05 + i * 0.085
        tone(t, 0.05, 1900 + i * 110, v=0.016, k="wind", pan=-0.2 + 0.05 * i)
    fx(40.7, "订单翻倍")
    tone(40.7, 0.45, 700, 1500, v=0.045, k="ping")
    for i in range(7):
        tone(40.15 + i * 0.02, 0.045, 2000 + i * 80, v=0.020, k="ping", pan=-0.3)
    for i in range(7):
        tone(41.16 + i * 0.02, 0.045, 2300 + i * 80, v=0.022, k="ping", pan=-0.1)
    for i in range(10):
        tone(42.04 + i * 0.016, 0.045, 2600 + i * 70, v=0.024, k="ping", pan=0.1)
    for i, t in enumerate([40.13, 41.14, 42.02]):
        note(t, [69, 74, 78][i], 0.050, 0.5, "flute", 0.2)
        note(t + 0.18, [73, 78, 81][i], 0.040, 0.5, "flute", 0.22)
    # 42.9-45.45: sell day — pulsing heartbeat + click-clicks
    for i in range(6):
        t = 43.0 + i * 0.42
        tone(t, 0.16, 70, 50, v=0.075, k="bass")
        tone(t + 0.18, 0.12, 62, 44, v=0.055, k="bass")
    tone(43.0, 1.6, 3000, v=0.018, k="wind")
    # finger tapping on phone at the tremble beats
    for t in [44.30, 44.42, 44.55, 44.68, 44.84]:
        tone(t, 0.035, 3200, v=0.030, k="ping", pan=0.2)
    fx(44.42, "卖出")
    # 45.45-48.8: SMS chime, then laugh then tears
    for i, (t, m) in enumerate([(46.42, 84), (46.58, 88), (46.74, 91)]):
        note(t, m, 0.070, 0.55, "ping", 0.25)
    fx(46.42, "短信亮起")
    for i in range(4):
        note(47.38 + i * 0.11, 72 + i * 2, 0.034, 0.26, "ping", 0.2)
    # tears: falling gentle tones after 48.1
    for i, t in enumerate([48.15, 48.32, 48.5]):
        tone(t, 0.55, 880 - i * 110, 440 - i * 40, v=0.040, k="flute", pan=-0.2 + 0.2 * i)
    fx(48.5, "后哭")

    # ---------------- Act 5 (48.8 - 60): quiet wisdom, resolve ----------------
    for i, t in enumerate([49.0, 49.4, 49.8, 50.15]):
        note(t, [69, 64, 62, 57][i], 0.032, 0.6, "ping", 0.15)
    for t, m in [(51.4, 62), (51.72, 64), (52.23, 60), (52.6, 62), (53.0, 64), (53.32, 67)]:
        note(t, m, 0.030, 0.42, "flute", -0.1)
    fx(52.23, "先想怎么赔")
    fx(53.37, "再想怎么赚")
    tone(54.05, 0.42, 520, 1040, v=0.038, k="ping")
    note(54.09, 81, 0.040, 0.6, "ping", 0.1)
    for i, t in enumerate([54.35, 54.55, 54.75]):
        tone(t, 0.06, 2400 + i * 300, v=0.020, k="ping", pan=0.25)
    # warning sign lands
    fx(55.26, "警示")
    tone(55.26, 0.3, 140, 70, v=0.065, k="bass")
    tone(55.26, 0.14, 1000, 620, v=0.034, k="ping")
    # final chord: resolve to D major (warm)
    for i, m in enumerate([50, 62, 66, 69, 74]):
        note(56.4 + i * 0.04, m, 0.038, 1.4, "flute" if i else "bass", 0.1)
    for i in range(6):
        note(57.0 + i * 0.32, [66, 69, 74, 69, 66, 62][i], 0.024, 0.55, "ping", 0.22 * math.sin(i))
    # fade the tail
    end = int(1.4 * SR)
    mix.music[-end:] *= np.linspace(1, 0, end)[:, None]
    return mix


if __name__ == "__main__":
    import pathlib
    from sound import Mix
    mix = build()
    pathlib.Path('/Users/xie_cd/workproject/huochairen/tenbagger/scratch4/project.json')
    mix.write('/Users/xie_cd/workproject/huochairen/tenbagger/project',
              '/Users/xie_cd/workproject/huochairen/tenbagger/work/tts/voice.wav')
    print('mix written, events', len(mix.events))
