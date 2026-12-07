from PIL import Image,ImageFilter,ImageOps,ImageEnhance
import numpy as np
U='C:/Users/aleja/'; A=U+'xv-kenya-jiomara/assets/'
def load(p): return Image.open(U+p).convert('RGBA')
def tint(im,dark,light):
    a=im.split()[3]; g=ImageOps.grayscale(im.convert('RGB')); g=ImageOps.autocontrast(g)
    c=ImageOps.colorize(g,dark,light).convert('RGBA'); c.putalpha(a); return c
def save(im,n,w,q=86):
    im=im.copy(); im.thumbnail((w,w),Image.LANCZOS); im.save(A+n,quality=q,method=6); print(n,im.size)
def blur(im,r):
    pad=int(r*3); b=Image.new('RGBA',(im.width+2*pad,im.height+2*pad),(0,0,0,0)); b.paste(im,(pad,pad),im)
    # premultiplicar para no dejar halo oscuro
    arr=np.array(b).astype(float); al=arr[...,3:]/255; arr[...,:3]*=al
    pm=Image.fromarray(arr.astype('uint8'),'RGBA').filter(ImageFilter.GaussianBlur(r)); arr=np.array(pm).astype(float)
    al=np.maximum(arr[...,3:]/255,1e-3); arr[...,:3]=np.clip(arr[...,:3]/al,0,255); return Image.fromarray(arr.astype('uint8'),'RGBA')
mo=load('save-the-date-daenerys/_ref/MariposaDoradaDer.webp')
ma=load('Downloads/mariposa-sin-fondo.png')
ca=load('boda-yenisei-y-juan-carlos/bb-candelabro.webp')
st=tint(load('cumple-yajaira-resendiz/assets/estrella-glitter.webp'),'#7a5a12','#fff3c4')
save(mo,'mariposa-oro.webp',520); save(ma,'mariposa-azul.webp',520)
save(ca,'candelabro.webp',420); save(st,'estrella-oro.webp',300)
# sprites de caida ~120px
save(mo,'caida-1.webp',120); save(ma,'caida-2.webp',120); save(st,'caida-3.webp',90)
# adornos difuminados grandes
save(blur(mo.resize((480,int(480*mo.height/mo.width))),9),'adorno-mariposa-oro.webp',560,80)
save(blur(ma.resize((480,int(480*ma.height/ma.width))),9),'adorno-mariposa-azul.webp',560,80)
fl=load('xv-kiara-nieto/assets/flor-a.webp'); fl=tint(fl,'#0c1a52','#e9b7c0')
save(blur(fl.resize((500,int(500*fl.height/fl.width))),10),'adorno-flor.webp',560,80)
save(blur(ca.resize((300,int(300*ca.height/ca.width))),7),'adorno-candelabro.webp',360,80)
