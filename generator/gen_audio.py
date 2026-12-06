import soundfile as sf, os, sys
from kokoro_onnx import Kokoro
from content import CH
k=Kokoro("kokoro-v1.0.onnx","voices-v1.0.bin")
for c in [int(x) for x in sys.argv[1:]]:
    ch=CH[c]
    jobs=[(f"audio/c{c}_intro.wav", f"{ch['name']}. {ch['title'].replace('k-NN','K N N').replace('(SVM)','').replace('HOG & LBP','HOG and L B P').replace('&','and')}.")]
    for i,s in enumerate(ch['scenes']):
        for j,(b,n) in enumerate(s['steps']):
            jobs.append((f"audio/c{c}_s{i}_t{j}.wav", n))
    for p,t in jobs:
        if os.path.exists(p): continue
        a,sr=k.create(t,voice="af_heart",speed=0.95,lang="en-us")
        sf.write(p+".tmp.wav",a,sr); os.rename(p+".tmp.wav",p)
    print("done",c,flush=True)
