# uso: trascrivi.py file.wav  -> parole con i tempi (per i sottotitoli)
import sys,subprocess,numpy as np,sherpa_onnx as so
d='/tmp/claude-0/voce/sherpa-onnx-whisper-small/small-'
r=so.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',language='it',num_threads=2)
for f in sys.argv[1:]:
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    s=r.create_stream();s.accept_waveform(16000,a);r.decode_stream(s);print(f,round(len(a)/16000,2),s.result.text,s.result.timestamps[:4])
