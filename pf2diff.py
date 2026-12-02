import struct,sys
def load(p):
    b=open(p,'rb').read(); i=0; secs={}; chix=None
    while i<len(b):
        name=b[i:i+4]; ln=struct.unpack('>I',b[i+4:i+8])[0]
        if name==b'DATA': break
        data=b[i+8:i+8+ln]
        if name==b'CHIX': chix=data
        else: secs[name.decode()]=data
        i+=8+ln
    g={}
    for k in range(0,len(chix),9):
        cp,fl,off=struct.unpack('>IBI',chix[k:k+9])
        w,h,xo,yo,dw=struct.unpack('>HHhhh',b[off:off+10])
        nb=(w*h+7)//8
        g[cp]=(w,h,xo,yo,dw,b[off+10:off+10+nb])
    return secs,g
sa,ga=load(sys.argv[1]); sb,gb=load(sys.argv[2])
for k in sorted(set(sa)|set(sb)):
    if sa.get(k)!=sb.get(k): print('header',k,sa.get(k),sb.get(k))
print('glyphs',len(ga),len(gb))
add=sorted(set(gb)-set(ga)); rem=sorted(set(ga)-set(gb))
print('added',[hex(c) for c in add]); print('removed',[hex(c) for c in rem])
ch=[c for c in ga if c in gb and ga[c]!=gb[c]]
print('changed',[hex(c) for c in sorted(ch)])
def draw(gl):
    w,h,xo,yo,dw,bits=gl; out=[]
    for y in range(h):
        out.append(''.join('#' if bits[(y*w+x)//8]>>(7-(y*w+x)%8)&1 else '.' for x in range(w)))
    return out
for c in (add+ch)[:10]:
    a=draw(ga[c]) if c in ga else []; bb=draw(gb[c])
    print(hex(c), 'old', ga.get(c,('-',))[:5], 'new', gb[c][:5])
    for y in range(max(len(a),len(bb))):
        print('  ',(a[y] if y<len(a) else '').ljust(18), bb[y] if y<len(bb) else '')
