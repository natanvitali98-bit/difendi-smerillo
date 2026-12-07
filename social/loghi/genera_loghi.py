from PIL import Image
W,H=30,34
def hexc(h): h=h.lstrip('#'); return (int(h[0:2],16),int(h[2:4],16),int(h[4:6],16),255)
def mask():
  m=set()
  for y in range(H):
    for x in range(W):
      cx=abs(x-(W-1)/2)
      if y==0 and cx>W/2-2: continue
      if y<19: m.add((x,y))
      else:
        k=(y-19)/(H-19); half=(W/2)*(1-k**1.5)
        if cx<=half-0.3: m.add((x,y))
  return m
M=mask()
def line(a,b):
  (x0,y0),(x1,y1)=a,b; pts=[]; dx=abs(x1-x0); dy=-abs(y1-y0); sx=1 if x0<x1 else -1; sy=1 if y0<y1 else -1; e=dx+dy
  while True:
    pts.append((x0,y0))
    if (x0,y0)==(x1,y1): break
    e2=2*e
    if e2>=dy: e+=dy; x0+=sx
    if e2<=dx: e+=dx; y0+=sy
  return pts
ROCCA=["XX.XX.XX.XX.XX",
       "XXXXXXXXXXXXXX",
       "sXXXXXXXXXXXXs",
       ".sXXXXXXXXXXs.",
       ".sXXXXKKXXXXs.",
       ".sXXXXKKXXXXs.",
       ".sXXXXXXXXXXs.",
       ".sXsXXXXXXsXs.",
       ".sXXXXXXXXXXs.",
       ".sXXXXXXXXXXs.",
       ".sXXXKKKKXXXs.",
       ".sXXKKKKKKXXs.",
       ".sXXKKKKKKXXs.",
       "sXXXKKKKKKXXXs",
       "XXXXKKKKKKXXXX"]
FAGGIO=["......XXXX......",
        "...XXXXXXXXXX...",
        "..XXXXHXXXXXXX..",
        ".XXXHXXXXXXXXXX.",
        "XXXXXXXXXXXXXXXs",
        "XXXXXXXXXXXXXXss",
        "XXXXXXXXXXXXXsss",
        ".XXXXXXXXXXXsss.",
        "..ssXXXXXXssss..",
        "....ss.BB.ss....",
        "......BBB.......",
        "......BB........",
        ".......BB.......",
        ".......BB.......",
        ".....BBBBBB....."]
def ciliegie():
  pts={}
  for (cx,cy) in [(3,11),(12,11)]:
    for y in range(cy-3,cy+3):
      for x in range(cx-3,cx+3):
        if (x-cx+0.5)**2+(y-cy+0.5)**2<=9.3: pts[(x,y)]='R' if (x-cx)+(y-cy)<2 else 'r'
    pts[(cx-2,cy-2)]='H'; pts[(cx-1,cy-2)]='H'; pts[(cx-2,cy-1)]='H'
  for p in line((8,2),(4,7))+line((8,2),(12,7)): pts.setdefault(p,'B')
  for p in [(8,0),(9,0),(10,0),(8,1),(9,1),(10,1),(11,1),(12,1),(9,2),(10,2),(11,2),(11,0)]: pts.setdefault(p,'G')
  pts[(12,2)]='g'; pts[(10,2)]='g'
  return pts
def grid(rows):
  return {(x,y):c for y,r in enumerate(rows) for x,c in enumerate(r) if c!='.'}
FR={'smerillo':('#e04830','#b23a24','#f58a6a',grid(ROCCA)),
    'sanmartino':('#3f9a4a','#2b7034','#72c97a',grid(FAGGIO)),
    'ceresola':('#3a78d0','#275aa6','#74a8f0',ciliegie())}
PAL={'X':'#f6ecd2','s':'#cbb88e','H':'#ffffff','K':'#2a1c10','B':'#8a5a30','R':'#e8402e','r':'#a82418','G':'#8ad06a','g':'#4f9a3e'}
K=hexc('#1a1206'); GOLD=hexc('#ffd03a'); GOLDD=hexc('#c99a1e')
def crest(col,dark,light,sym):
  im=Image.new('RGBA',(W+2,H+3),(0,0,0,0)); p=im.load()
  C,D,L=hexc(col),hexc(dark),hexc(light)
  def inM(x,y): return (x,y) in M
  for (x,y) in M:
    d=min([r for r in range(1,4) if any(not inM(x+dx*r//1 if False else x+dx,y+dy) for dx,dy in [(-r,0),(r,0),(0,-r),(0,r)] for _ in [0])] or [9])
  for (x,y) in M:
    e1=any(not inM(x+dx,y+dy) for dx,dy in [(-1,0),(1,0),(0,-1),(0,1)])
    e2=any(not inM(x+dx,y+dy) for dx,dy in [(-2,0),(2,0),(0,-2),(0,2)])
    e3=any(not inM(x+dx,y+dy) for dx,dy in [(-3,0),(3,0),(0,-3),(0,3)])
    if e1: c=K
    elif e2: c=GOLD if (x<W/2 or y<3) else GOLDD
    elif e3: c=K
    else:
      c=C
      if x<=6 and y<H-10: c=L
      if y>=H-9: c=D
    p[x+1,y+1]=c
  # drop shadow under
  sw=max(x for x,y in sym)+1; sh=max(y for x,y in sym)+1
  ox=(W-sw)//2+1; oy=(H-sh)//2-1
  pts={(ox+x,oy+y):hexc(PAL[c]) for (x,y),c in sym.items()}
  for (x,y) in list(pts):
    for dx,dy in [(-1,0),(1,0),(0,-1),(0,1),(1,1)]:
      q=(x+dx,y+dy)
      if q not in pts and p[q][3]>0 and p[q]!=K: p[q]=K
  for q,c in pts.items(): p[q]=c
  return im
for k,(c,d,l,s) in FR.items():
  im=crest(c,d,l,s); im.save(f'{k}_1x.png'); im.resize((im.width*20,im.height*20),Image.NEAREST).save(f'logo_{k}.png')
big=Image.new('RGBA',(3*(32*20)+120,37*20),(30,34,90,255))
for i,k in enumerate(FR): im=Image.open(f'logo_{k}.png'); big.paste(im,(i*(32*20+60),0),im)
big.save('tre.png'); print('ok')
