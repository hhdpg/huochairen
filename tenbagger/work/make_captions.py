import json, pathlib

W = json.loads(pathlib.Path('/Users/xie_cd/workproject/huochairen/tenbagger/work/tts/words_shifted.json').read_text(encoding='utf-8'))

CUE_WORD_RANGES = [
    (0, 1), (2, 3), (4, 7), (8, 11),
    (12, 17), (18, 24),
    (25, 33), (34, 37),
    (38, 40), (41, 43),
    (44, 47), (48, 49),
    (50, 55), (56, 64),
    (65, 66), (67, 69),
    (70, 73), (74, 77),
    (78, 81), (82, 86), (87, 90),
    (91, 94), (95, 98), (99, 104),
    (105, 108), (109, 109), (110, 110), (111, 111),
    (112, 117), (118, 121), (122, 125),
    (126, 128), (129, 132), (133, 139),
    (140, 143), (144, 145), (146, 148), (149, 151),
]

STORY = pathlib.Path('/Users/xie_cd/workproject/huochairen/tenbagger/project/story.txt').read_text(encoding='utf-8')
lines = [l.strip() for l in STORY.splitlines() if l.strip()]


def tokens(s):
    import re
    return re.findall(r'[\u4e00-\u9fffA-Za-z0-9]+', s)


# Build cue text from word ranges, using the script's punctuation by locating words in the story text sequentially.
words_chars = []
idx = 0
word_spans = []
for w in W:
    wd = w['word']
    word_spans.append((idx, idx + len(wd)))
    idx += len(wd)
flat = ''.join(w['word'] for w in W)

# Recover cue texts preserving punctuation from story: walk through story tokens and map.
story_plain = ''.join(lines)  # no spaces
# align story_plain to flat by stripping punctuation from story_plain
import re
s_tokens = re.findall(r'[\u4e00-\u9fffA-Za-z0-9]+', story_plain)
w_tokens = re.findall(r'[\u4e00-\u9fffA-Za-z0-9]+', flat)
assert ''.join(s_tokens) == ''.join(w_tokens), ('mismatch', len(''.join(s_tokens)), len(''.join(w_tokens)))

cues = []
for a, b in CUE_WORD_RANGES:
    text = ''.join(W[i]['word'] for i in range(a, b + 1))
    start = round(W[a]['start'] - 0.04, 3)
    end = round(W[b]['end'] + 0.10, 3)
    cues.append({'start': start, 'end': end, 'text': text})

# Prevent overlaps and extend into gaps where there is room
for i, c in enumerate(cues):
    nxt = cues[i + 1]['start'] if i + 1 < len(cues) else 60.0
    c['end'] = round(min(c['end'], nxt - 0.03), 3)
    if i == 0:
        c['start'] = round(max(0.0, W[0]['start'] - 0.14), 3)
    if i == len(cues) - 1:
        c['end'] = 59.6

# Verify tokens equal story tokens
cue_tokens = ''.join(''.join(tokens(c['text'])) for c in cues)
assert cue_tokens == ''.join(s_tokens), (cue_tokens[:80], ''.join(s_tokens)[:80])

out = pathlib.Path('/Users/xie_cd/workproject/huochairen/tenbagger/project')
out.joinpath('captions.json').write_text(json.dumps(cues, ensure_ascii=False, indent=1), encoding='utf-8')
words_out = [{'word': w['word'], 'start': round(w['start'], 3), 'end': round(w['end'], 3)} for w in W]
out.joinpath('words.json').write_text(json.dumps(words_out, ensure_ascii=False, indent=1), encoding='utf-8')
for c in cues:
    print(f"{c['start']:6.2f}-{c['end']:6.2f}  {c['text']}")
