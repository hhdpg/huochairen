import asyncio, json, pathlib, subprocess, wave
import numpy as np

PROJ = pathlib.Path('project')
STORY = (PROJ/'story.txt').read_text(encoding='utf-8')
LINES = [l.strip() for l in STORY.splitlines() if l.strip()]
TEXT = ' '.join(LINES)
VOICE = 'zh-CN-YunxiNeural'
RATE = '+17%'
LEAD = 0.30
SR = 48000
DURATION = 60.0

async def synth():
    import edge_tts
    for attempt in range(5):
        try:
            comm = edge_tts.Communicate(TEXT, VOICE, rate=RATE, boundary='WordBoundary')
            words=[]; chunks=[]
            async for ch in comm.stream():
                if ch['type']=='audio': chunks.append(ch['data'])
                elif ch['type']=='WordBoundary':
                    words.append({'word':ch['text'],'offset':ch['offset']/1e7,'dur':ch['duration']/1e7})
            if len(words)>50 and sum(map(len,chunks))>50000:
                return b''.join(chunks), words
        except Exception as e:
            print('retry', attempt, e.__class__.__name__)
            await asyncio.sleep(2*(attempt+1))
    raise RuntimeError('tts failed')

audio, words = asyncio.run(synth())
raw = pathlib.Path('work/tts/raw.mp3'); raw.write_bytes(audio)
wav = pathlib.Path('work/tts/raw.wav')
subprocess.run(['ffmpeg','-v','error','-y','-i',str(raw),'-ar',str(SR),'-ac','1','-c:a','pcm_s16le',str(wav)],check=True)
with wave.open(str(wav)) as w:
    pcm = np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float32)/32768.0
lead_n = int(LEAD*SR)
padded = np.concatenate([np.zeros(lead_n,dtype=np.float32), pcm])
out = pathlib.Path('work/tts/voice.wav')
with wave.open(str(out),'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(padded,-1,1)*32767).astype('<i2').tobytes())
print('voice duration', round(len(padded)/SR,3))

W = [{'word':x['word'],'start':round(x['offset']+LEAD,3),'end':round(x['offset']+x['dur']+LEAD,3)} for x in words]
pathlib.Path('work/tts/words_shifted.json').write_text(json.dumps(W,ensure_ascii=False,indent=1),encoding='utf-8')
# print compact running text with indices for cue planning
buf=[]
for i,x in enumerate(W):
    buf.append(f"{i}:{x['word']}@{x['start']:.2f}-{x['end']:.2f}")
print(' | '.join(buf))
