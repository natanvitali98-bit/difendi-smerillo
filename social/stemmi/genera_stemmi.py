import numpy as np, math
from PIL import Image
from scipy import ndimage as nd
W,H=40,46
def hx(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16) for i in (0,2,4)]+[255],np.uint8)
OUT=hx('#140c22')
GOLD=[hx(c) for c in ['#5a2a1c','#9a5418','#d48e1e','#f6c43a','#ffe98a','#fffbe0']]  # 0 dark..5 spec
RAMP={
 'red':  [hx(c) for c in ['#3a0c26','#6e1426','#a8261f','#d0402a','#ee6a3a']],
 'green':[hx(c) for c in ['#0c2228','#16443a','#1f6a3c','#2f8c42','#56ae4e']],
 'blue': [hx(c) for c in ['#12143e','#1c2e78','#2850b0','#3a72d6','#64a0f0']],
}
# shield shapes (game SAGOME, scaled x2 and centered in 40x46)
def S_torre(x,y):
  if y<2 or y>43 or x<2 or x>37: return False
  if y<6: return x<=9 or 15<=x<=24 or x>=30
  if y<33: return True
  return abs(x-19.5)<=17.6-(y-33)*1.65
def S_francese(x,y):
  if y<2 or y>43 or x<2 or x>37: return False
  if y<34: return True
  return abs(x-19.5)<=17.6-(y-34)*2.0-((y-34)**2)*0.02
def S_gotico(x,y):
  if y<1 or y>43 or x<2 or x>37: return False
  if y<12:
    q=(12-y)/10.6; return abs(x-19.5)<=17.6*math.sqrt(max(0,1-q*q))
  if y<24: return True
  return abs(x-19.5)<=17.6-(y-24)*0.95
def mask(fn): return np.array([[1 if fn(x,y) else 0 for x in range(W)] for y in range(H)],bool)
L=np.array([-0.62,-0.78])
def crest(fn,field,sym):
  M=mask(fn)
  img=np.zeros((H,W,4),np.uint8)
  din=nd.distance_transform_cdt(M,metric='chessboard')  # 1 at edge
  # gradient of smooth distance for normals
  sd=nd.gaussian_filter(nd.distance_transform_edt(M).astype(float),1.0)
  gy,gx=np.gradient(sd)
  R=RAMP[field]
  for y in range(H):
    for x in range(W):
      if not M[y,x]: continue
      d=din[y,x]; n=np.array([gx[y,x],gy[y,x]]); nn=np.linalg.norm(n)+1e-6; n=n/nn  # points inward
      lit=-(n@L)  # outer face normal = -n ; lit if facing light
      if d>=4 and fn is S_torre and y<9: d=3
      if d==1: c=OUT
      elif d==2: c=GOLD[4] if lit>0.3 else GOLD[1] if lit<-0.3 else GOLD[3]
      elif d==3: c=GOLD[3] if lit>-0.3 else GOLD[2]
      elif d==4: c=GOLD[0]
      else:
        c=R[2]
        if d==5: c=R[1] if lit>0.25 else R[3] if lit<-0.25 else R[2]
        img[y,x]=c; continue
      img[y,x]=c
  # field diaper pattern (heraldic damask) subtle
  for y in range(H):
    for x in range(W):
      if M[y,x] and din[y,x]>=6:
        if ((x+y)%8==0 or (x-y)%8==0) and (x//4+y//4)%2==0: img[y,x]=R[3] if din[y,x]>6 else img[y,x]
  # sheen: soft highlight cluster top-left of field
  for y in range(H):
    for x in range(W):
      if False: img[y,x]=R[4] if (x-11)**2/30+(y-12)**2/14<1 else R[3]
  # specular on gold
  for (sx,sy) in spec_points(M,din,gx,gy): img[sy,sx]=GOLD[5]
  # symbol
  paste_sym(img,M,din,sym,field)
  return img
def spec_points(M,din,gx,gy):
  pts=[]
  ys,xs=np.where(din==2)
  best=sorted(zip(xs,ys),key=lambda p:p[0]+p[1])[:3]
  return best[1:3]
# ---------- symbols: char maps. o=selout dark, 1..4 ramp (dark->light), 5 spec, k=hole
PAL={
 'stone':[hx(c) for c in ['#4a2c2a','#8a6248','#c09a6c','#e6cc98','#fff4d6']],
 'leaf': [hx(c) for c in ['#0e2a1e','#1f5a28','#3e8c2e','#78c040','#c6ee70']],
 'bark': [hx(c) for c in ['#2a1410','#5a3018','#8a5228','#b07a40','#d8a868']],
 'roof': [hx(c) for c in ['#3a0c1a','#7a1c1c','#b83a24','#e0623a','#ff9a5a']],
 'gold': GOLD[1:],
}
TORRE=[
"..oooo..oooo..oooo..",
"..o44o..o43o..o43o..",
"..o43o..o43o..o32o..",
".oo43oooo43oooo32oo.",
".o4444333333333322o.",
".o4433333333333221o.",
".oooooooooooooooooo.",
"..o4433333333332o...",
"..o4433333333322o...",
"..o44333kk333322o...",
"..o44333kk333322o...",
"..o44333kk333322o...",
"..o4433333333322o...",
"..o4o333o3333o22o...",
"..o4433333333322o...",
"..o4433333333322o...",
"..o44333oooo3322o...",
"..o4433okkkko322o...",
"..o443okkkkkko22o...",
"..o443okkkkkko22o...",
"..o443okkkkkko22o...",
".oo443okkkkkko22oo..",
".o4433okkkkkko3221o.",
".oooooooooooooooooo.",
]
FAGGIO=[
".......oooooo.......",
".....oo444433oo.....",
"....o4445443333o....",
"...o445444433322o...",
"..o44444443333222o..",
".o4454443333332222o.",
".o4444433333322221o.",
"o444433333322222211o",
"o443333333222222111o",
"o43333332222o2221111o"[0:20],
".o333322222o.o2111o.",
"..o3322211o...o11o..",
"...oo2211oBBo..oo...",
".....ooo.oBBo.......",
".........oBBo.......",
".........oBBoo......",
"........oBBBBo......",
".......oBBBBBBo.....",
"......oooooooooo....",
]
CHIESA=[
"........ooo.........",
"........oGo...ooo...",
"......oooGooo.oRo...",
"......oGGGGGo.oRRo..",
"......oooGooo.oRRRo.",
"........oGo..ooRRRoo",
".......ooRoo.o4332o.",
"......oRRRRRoo4kk2o.",
".....oRRRRRRRo4kk2o.",
"....oRRRRRRRRRo432o.",
"...oRRRRRRRRRRRo32o.",
"..ooooooooooooooo2o.",
"...o44333333332o32o.",
"...o44333oo3332o32o.",
"...o4433okko332o32o.",
"...o44333oo3332o32o.",
"...o44333333332o32o.",
"...o4433oooo332o32o.",
"...o443okkkko32o32o.",
"...o443okkkko32o32o.",
"...o443okkkko32o32o.",
"..oo443okkkko32oo2oo",
"..oooooooooooooooooo",
]

def gen_torre():
  w,h=17,21; g=[['.']*w for _ in range(h)]
  def inside(x,y):
    if y<3: return (0<=x<=3) or (7<=x<=9) or (13<=x<=16)
    if y<6: return True
    if y<h-1: return 1<=x<=15
    return True
  for y in range(h):
    for x in range(w):
      if not inside(x,y): continue
      v='4' if x<=3 else '3' if x<=11 else '2' if x<=13 else '1'
      if y in (0,3) and x<=9 and v!='1': v='5' if x<=2 else '4'
      g[y][x]=v
  for y in range(8,11): g[y][8]='k'
  for y in range(14,h-1):
    for x in range(6,11):
      if x in (6,10) and y<15: continue
      g[y][x]='k'
  g[14][6]='2'; g[14][10]='1'
  for (x,y,v) in [(2,8,'3'),(3,8,'3'),(4,12,'2'),(5,12,'2'),(12,9,'1'),(13,9,'1'),(12,16,'1'),(13,16,'1'),(2,16,'3'),(3,16,'3')]:
    if g[y][x] not in '.k': g[y][x]=v
  for x in range(1,16):
    if g[6][x] not in '.k': g[6][x]='2' if x<12 else '1'
  return outline(g)
def outline(g):
  h=len(g); w=len(g[0]); G=[['.']*(w+2) for _ in range(h+2)]
  for y in range(h):
    for x in range(w): G[y+1][x+1]=g[y][x]
  O=[r[:] for r in G]
  for y in range(h+2):
    for x in range(w+2):
      if G[y][x]!='.': continue
      if any(0<=y+dy<h+2 and 0<=x+dx<w+2 and G[y+dy][x+dx] not in '.' for dx,dy in [(-1,0),(1,0),(0,-1),(0,1)]): O[y][x]='o'
  # interior outline around holes k: none (holes dark already)
  return [''.join(r) for r in O]
def gen_faggio():
  w,h=24,25; g=[['.']*w for _ in range(h)]
  C=[(12,6,5.6),(7,9,4.6),(17,9,4.8),(5,13,3.6),(19,13,3.8),(9,13,5),(15,13,5),(12,11,5.5),(12,15,3.6)]
  lx,ly=-0.6,-0.8
  for y in range(h):
    for x in range(w):
      best=None
      for (cx,cy,r) in C:
        d=math.hypot(x+0.5-cx,y+0.5-cy)
        if d<=r:
          nx=(x+0.5-cx)/r; ny=(y+0.5-cy)/r; sh=nx*lx+ny*ly  # >0 lit
          k=d/r
          if best is None or k<best[0]: best=(k,sh)
      if best:
        k,sh=best
        v='4' if sh>0.45 else '3' if sh>0.0 else '2' if sh>-0.5 else '1'
        if k>0.86 and sh<0.2: v='1'
        g[y][x]=v
  # highlight clusters
  for (x,y) in [(9,3),(10,3),(10,2),(4,7),(5,6),(8,8),(14,7)]:
    if g[y][x]!='.': g[y][x]='5'
  # trunk
  for y in range(17,h):
    for x in range(10,14):
      g[y][x]='B'
  for (x,y) in [(9,23),(14,23),(8,24),(9,24),(14,24),(15,24),(9,22),(14,22)]: g[y][x]='B'
  for (x,y) in [(9,17),(14,17),(8,16),(15,16)]: g[y][x]='B'
  return outline(g)

def paste_sym(img,M,din,sym,field):
  rows,kind=sym
  h=len(rows); w=max(len(r) for r in rows)
  ox=(W-w)//2; oy=(H-h)//2+ {'torre':-1,'faggio':0,'chiesa':-3}[kind]
  for y,r in enumerate(rows):
    for x,ch in enumerate(r):
      if ch=='.': continue
      X,Y=ox+x,oy+y
      if ch=='o': c=OUT if kind!='faggio' else PAL['leaf'][0]
      elif ch=='k': c=RAMP[field][0]
      elif ch in '12345':
        mat='stone' if kind in('torre','chiesa') else 'leaf'
        c=PAL[mat][int(ch)-1]
      elif ch=='B': c=PAL['bark'][3] if x<(w//2)-1 else PAL['bark'][2] if x<(w//2)+1 else PAL['bark'][1]
      elif ch=='R':
        c=PAL['roof'][3] if (x+y)<(w//2+6) else PAL['roof'][2]
      elif ch=='G': c=GOLD[4]
      img[Y,X]=c
  # selout for faggio trunk outline handled; drop shadow of symbol onto field (1px down-right)
def build():
  out={}
  out['smerillo']=crest(S_torre,'red',(gen_torre(),'torre'))
  out['sanmartino']=crest(S_francese,'green',(gen_faggio(),'faggio'))
  out['ceresola']=crest(S_gotico,'blue',(CHIESA,'chiesa'))
  return out
if __name__=='__main__':
  o=build(); big=Image.new('RGBA',(3*(W*10)+80,H*10+40),(28,35,102,255))
  for i,(k,a) in enumerate(o.items()):
    im=Image.fromarray(a,'RGBA'); im.save(f'px_{k}.png'); im2=im.resize((W*10,H*10),Image.NEAREST); im2.save(f'pxbig_{k}.png'); big.paste(im2,(20+i*(W*10+20),20),im2)
  big.save('px_prev.png'); print('ok')
