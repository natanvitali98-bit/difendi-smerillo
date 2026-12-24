import soundfile as sf,numpy as np
from kokoro_onnx import Kokoro
k=Kokoro('/tmp/claude-0/dl/kokoro-v1.0.onnx','/tmp/claude-0/dl/voices-v1.0.bin')
print([v for v in k.get_voices() if v[0]=='i'])
T="Ho messo il mio paese in un videogioco. E ora lo attaccano. Tu, dove metti la torre?"
for v in ('im_nicola','if_sara'):
    s,r=k.create(T,voice=v,speed=1.05,lang='it');sf.write(v+'.wav',s,r);print(v,len(s)/r)
