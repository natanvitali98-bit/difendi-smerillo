src=open('/home/claude/difendi-smerillo/strumenti-video/tempo-reale/suono_rt.py').read().split('\n')
i=next(k for k,l in enumerate(src) if l.startswith('t=.03'))
exec('\n'.join(src[:i]).replace('D=23.8','D=7.8'))
for k in range(5):
    t=k*.92+.02;metti(t,legno(),1.0,-.2);metti(t,nota(880 if k<4 else 1174.7,.12,.04),.3);metti(t+.46,legno(),.45,.2)
metti(4.55,soffio(.85,300,2800,.8),1.2);metti(5.3,botto(48,.9),1.5)
for k,f in enumerate((523.3,659.3,784,1046.5)): metti(5.3+k*.07,nota(f,.6,.25),.24,-.4+k*.27)
metti(6.2,nota(1046.5,.3,.09),.26,-.2);metti(6.28,nota(1568,.4,.12),.26,.2);metti(7.05,soffio(.7,2600,300,.3),.9)
m,_=librosa.load('/tmp/claude-0/mus/fma-holizna-game-boi-2.mp3',sr=R,mono=False);y=librosa.resample(librosa.to_mono(m),orig_sr=R,target_sr=22050);tp,bt=librosa.beat.beat_track(y=y,sr=22050,units='time');r=librosa.feature.rms(y=y,hop_length=22050)[0];print(tp)
ini=max((q-5.3 for q in bt if 9<q<len(y)/22050-8),key=lambda s:r[int(s):int(s)+8].mean());M=m[:,int(ini*R):int(ini*R)+N].T.copy();M=M/np.sqrt((M**2).mean())*.13;tt=np.arange(N)/R;M*=np.interp(tt,[0,.03,4.5,4.65,5.25,5.3,7.75,7.8],[0,.75,.75,.3,.3,1.1,1,0])[:,None]
sf.write('a_.wav',np.tanh(M+fx[:N]*.27),R);subprocess.run('ffmpeg -v error -y -i a_.wav -af loudnorm=I=-14:TP=-1.2 -ar 48000 a.wav',shell=True)
