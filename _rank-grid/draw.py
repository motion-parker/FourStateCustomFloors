import json, sys
from PIL import Image, ImageDraw, ImageFont
d = '/tmp/claude-0/-home-user/1c6c0202-c6ee-5111-8619-2a1d53c162d2/scratchpad/'
key, label = sys.argv[1], sys.argv[2]
pts = json.load(open(d + f'grid-{key}.json'))
S = 2; cell = 120*S; pad = 60*S; N = 7; top = 150*S
W = pad*2 + cell*N; H = top + cell*N + 310*S
im = Image.new('RGB', (W, H), 'white'); dr = ImageDraw.Draw(im, 'RGBA')
F = lambda s, b=False: ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-' + ('Bold' if b else 'Medium') + '.otf', s*S)
G, Y, R = (46,160,67), (232,168,24), (216,64,52)
lat0, lat1 = 37.15+0.075, 36.25-0.075; lon0, lon1 = -95.07-0.095, -93.93+0.095
xy = lambda la, lo: (pad + (lo-lon0)/(lon1-lon0)*cell*N, top + (lat0-la)/(lat0-lat1)*cell*N)
dr.rounded_rectangle([pad, top, pad+cell*N, top+cell*N], radius=18*S, fill=(244,246,243))
towns = {'Joplin':(37.084,-94.513,'r'),'Neosho':(36.869,-94.368,'u'),'Miami':(36.874,-94.877,'u'),'Anderson':(36.651,-94.443,'r'),
         'Grove':(36.594,-94.769,'u'),'Noel':(36.546,-94.486,'d'),'Pineville':(36.594,-94.384,'r'),'Jay':(36.421,-94.797,'d'),
         'Bella Vista':(36.481,-94.273,'r'),'Bentonville':(36.373,-94.209,'d')}
for n,(la,lo,_) in towns.items():
    x,y = xy(la,lo); dr.ellipse([x-6*S,y-6*S,x+6*S,y+6*S], fill=(18,18,18))
def badge(cx, cy, r, rk, small=False):
    col = G if rk and rk <= 3 else Y if rk else R
    dr.ellipse([cx-r,cy-r,cx+r,cy+r], fill=col, outline='white', width=3*S)
    if rk:
        f = F(15 if small else 24, True); t = str(rk); w = dr.textlength(t, font=f)
        dr.text((cx-w/2, cy-(10 if small else 14)*S), t, font=f, fill='white')
    else:
        k = r*0.32; dr.line([cx-k,cy-k,cx+k,cy+k], fill='white', width=5*S if not small else 4*S); dr.line([cx-k,cy+k,cx+k,cy-k], fill='white', width=5*S if not small else 4*S)
for p in pts:
    badge(pad+p['col']*cell+cell/2, top+p['r']*cell+cell/2, 27*S, p.get('rank'))
for n,(la,lo,side) in towns.items():
    x,y = xy(la,lo); f = F(15,True); w = dr.textlength(n, font=f); h = 22*S
    if side == 'r': bx,by = x+10*S, y-h/2
    elif side == 'u': bx,by = x-w/2-6*S, y-h-10*S
    else: bx,by = x-w/2-6*S, y+(32 if n=='Noel' else 10)*S
    dr.rounded_rectangle([bx,by,bx+w+12*S,by+h], radius=6*S, fill=(255,255,255,240), outline=(18,18,18,60), width=1*S)
    dr.text((bx+6*S,by+2*S), n, font=f, fill=(18,18,18))
dr.text((pad,30*S), 'Where Four State Custom Floors shows up on Google Maps', font=F(22,True), fill=(18,18,18))
# search box
sf = F(20,True); q = f'"{label}"'; qw = dr.textlength(q, font=sf)
dr.rounded_rectangle([pad, 70*S, pad+qw+64*S, 112*S], radius=21*S, fill=(255,255,255), outline=(200,204,198), width=2*S)
cx, cy = pad+22*S, 91*S; dr.ellipse([cx-8*S,cy-8*S,cx+6*S,cy+6*S], outline=(90,94,88), width=3*S); dr.line([cx+4*S,cy+4*S,cx+10*S,cy+10*S], fill=(90,94,88), width=3*S)
dr.text((pad+42*S, 79*S), q, font=sf, fill=(18,18,18))
dr.text((pad+qw+80*S, 82*S), '49 searches about 10 miles apart  ·  Dec 3, 2026', font=F(14), fill=(90,94,88))
t3 = sum(1 for p in pts if p.get('rank') and p['rank'] <= 3); t10 = sum(1 for p in pts if p.get('rank') and p['rank'] > 3); no = 49-t3-t10
ky = top + cell*N + 30*S
dr.text((pad, ky), 'What the colors mean', font=F(17,True), fill=(18,18,18))
rows = [(1,'Top 3', f'One of the first few businesses people see. {t3} of 49 spots.'),
        (5,'4 to 10', f'On the list, but people have to scroll to find him. {t10} of 49 spots.'),
        (None,'Not shown', f'Google listed 7 to 10 businesses from that spot and he wasn\'t one of them. {no} of 49 spots.')]
for i,(rk,t,desc) in enumerate(rows):
    y = ky + 40*S + i*58*S; badge(pad+20*S, y+20*S, 20*S, rk, small=True)
    dr.text((pad+56*S, y+1*S), t, font=F(16,True), fill=(18,18,18)); dr.text((pad+56*S, y+22*S), desc, font=F(14), fill=(70,74,68))
y = ky + 40*S + 3*58*S + 6*S
dr.ellipse([pad+14*S,y+4*S,pad+26*S,y+16*S], fill=(18,18,18)); dr.text((pad+56*S, y), 'Town location. The number in each circle is his rank when searching from that spot.', font=F(14), fill=(70,74,68))
out = d + f'tim-maps-{key}.png'; im.save(out); print(out, t3, t10, no)
