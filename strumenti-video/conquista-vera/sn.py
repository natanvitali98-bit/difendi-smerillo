src=open('/home/claude/difendi-smerillo/strumenti-video/tempo-reale/suono_rt.py').read().split('\n')
i=next(k for k,l in enumerate(src) if l.startswith('t=.03'))
exec('\n'.join(src[:i]).replace('D=23.8','D=3.8'))
F=1/60;metti(0,soffio(.5,300,1500,.4),.7);t=.0
while t<50*F: metti(t,passo(),.9,rng.uniform(-.5,.5));metti(t+.03,tonfo(70,.2),.5);t+=.085
metti(50*F,botto(44,1.0),2.2);metti(50*F,metallo(),.7);metti(50*F+.04,lama(),.8)
s=soffio(.62,3000,300,.8);metti(88*F,s[::-1].copy(),1.2)
for k in range(12): metti(88*F+k*.045,legno(),.22+.02*k,rng.uniform(-.6,.6))
metti(130*F,botto(90,.3),.7);
for k,f in enumerate((523.3,659.3,784)): metti(132*F+k*.07,nota(f,.6,.2),.3,-.3+.3*k)
metti(196*F,legno(),1.0)
for k in range(9): metti(198*F+k*.045,nota(1900+170*(k%4),.22,.05),.22,rng.uniform(-.6,.6))
x=np.tanh(fx[:N]*.55);sf.write('s_.wav',x,R)
subprocess.run('ffmpeg -v error -y -i s_.wav -af loudnorm=I=-15:TP=-1.5 -ar 48000 s.wav && ffmpeg -v error -y -i v.mp4 -i s.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart inizio.mp4',shell=True)
