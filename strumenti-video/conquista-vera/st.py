from PIL import Image,ImageDraw,ImageFont
import glob
F=sorted(glob.glob('[0-9]*.jpg'))
def cap(im,righe,y):
    d=ImageDraw.Draw(im)
    for tx,k,c in righe:
        f=ImageFont.truetype('l.ttf',k)
        while d.textlength(tx,font=f)>960:k-=2;f=ImageFont.truetype('l.ttf',k)
        d.text((540,y+7),tx,font=f,fill='#141433',anchor='mm',stroke_width=int(k*.14),stroke_fill='#141433');d.text((540,y),tx,font=f,fill=c,anchor='mm',stroke_width=int(k*.13),stroke_fill='#141433');y+=int(k*1.12)
def taglia(f,box):
    im=Image.open(f).convert('RGB');x,y,w=box;return im.crop((x,y,x+w,y+w*16//9)).resize((1080,1920),Image.LANCZOS)
G='#ffd03a'
a=taglia(F[3],(0,0,1080));cap(a,[('MI HANNO PROPOSTO',104,'#fff'),('UN MATRIMONIO',130,G)],250)
b=taglia(F[6],(90,130,860));cap(b,[('...E POI MI',110,'#fff'),('HANNO TRADITO',140,G)],1290)
c=taglia(F[-1],(0,0,1080));cap(c,[('E ADESSO VOGLIONO',100,'#fff'),('UN ALTRO PATTO?!',130,G)],1500)
S=Image.new('RGB',(3300,1920),'#0c1030')
for i,q in enumerate((a,b,c)):S.paste(q,(i*1110,0))
S.resize((2200,1280),Image.LANCZOS).save('st.jpg',quality=92)
