import os
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR, MSO_AUTO_SIZE
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from PIL import Image, ImageOps
D='/tmp/claude-0/-home-user/aa85d233-831d-5e12-bf14-2ae561c4274c/scratchpad/sf/'
T='/root/.claude/projects/-home-user/aa85d233-831d-5e12-bf14-2ae561c4274c/tool-results/mcp-Google_Drive-blob-'
ST='/tmp/claude-0/-home-user/aa85d233-831d-5e12-bf14-2ae561c4274c/scratchpad/birds/pack/SFW Santa Fe Animal Stickers/Cutouts/SFW-santa-fe-'
BR='/home/user/SFWassetlibrarycontentautomation/apps/web/public/wormhole/brand/'
px=lambda v:Emu(int(round(v*9525)))
GREEN=RGBColor(0x15,0x68,0x26); DEEP=RGBColor(0x22,0x37,0x1F); CREAM=RGBColor(0xF4,0xF1,0xEA); SOIL=RGBColor(0x4F,0x34,0x33); INK=RGBColor(0x33,0x31,0x30)
FONT='Times New Roman'
P=Presentation(); P.slide_width=px(1080); P.slide_height=px(1350)
def nostyle(sh):
    st=sh._element.find(qn('p:style'))
    if st is not None: sh._element.remove(st)
def rect(s,x,y,w,h,col,name):
    r=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,px(x),px(y),px(w),px(h)); r.fill.solid(); r.fill.fore_color.rgb=col; r.line.fill.background(); r.name=name; nostyle(r); return r
def photo(s,blob,x,y,w,h,name,fx=0.5,fy=0.5):
    im=Image.open(T+blob+'.jpg').convert('RGB'); im=ImageOps.fit(im,(int(w*2),int(h*2)),Image.LANCZOS,centering=(fx,fy))
    p=D+name.replace(' ','_').replace(':','')+'.jpg'; im.save(p,quality=90)
    pic=s.shapes.add_picture(p,px(x),px(y),px(w),px(h)); pic.name=name; return pic
def sticker(s,n,x,y,w,rot,name):
    im=Image.open(ST+n+'.png'); h=w*im.height/im.width
    pic=s.shapes.add_picture(ST+n+'.png',px(x),px(y),px(w),px(h)); pic.rotation=rot; pic.name=name; return pic
def text(s,x,y,w,h,lines,size,col,name,bold=False,align=PP_ALIGN.LEFT,anchor=MSO_ANCHOR.TOP,lh=1.1):
    tb=s.shapes.add_textbox(px(x),px(y),px(w),px(h)); tb.name=name; tf=tb.text_frame
    tf.word_wrap=True; tf.auto_size=MSO_AUTO_SIZE.NONE; tf.vertical_anchor=anchor
    for a in ('margin_left','margin_right','margin_top','margin_bottom'): setattr(tf,a,0)
    for i,l in enumerate(lines):
        pa=tf.paragraphs[0] if i==0 else tf.add_paragraph(); pa.alignment=align
        pa.line_spacing=Pt(size*0.75*lh)
        r=pa.add_run(); r.text=l; r.font.name=FONT; r.font.size=Pt(size*0.75); r.font.bold=bold; r.font.color.rgb=col
    return tb
def logo(s,white=True):
    f=BR+('sfw-foundation-logo-white.png' if white else 'sfw-foundation-logo-colour.png')
    im=Image.open(f); w=140; h=w*im.height/im.width
    pic=s.shapes.add_picture(f,px(1080-64-w),px(1350-56-h),px(w),px(h)); pic.name='SFW logo'
def blank(): return P.slides.add_slide(P.slide_layouts[6])
M=72
# 1 cover: full photo + deep band at bottom
s=blank()
photo(s,'1796754548053-hg4xsl',-3,-3,1086,900,'Photo: Apricot blossom at sunset',fy=0.35)
rect(s,-3,897,1086,456,DEEP,'Deep green band')
text(s,M,950,880,200,['Santa Fe,','in pictures'],86,CREAM,'Headline',bold=True,lh=1.0)
text(s,M,1150,700,70,['Synergia Ranch, New Mexico'],52,CREAM,'Details')
sticker(s,'mountain-bluebird-flying',800,60,210,-8,'Sticker: Mountain bluebird')
logo(s,True)
# 2 cream, three bird photos
s=blank(); rect(s,-3,-3,1086,1356,CREAM,'Cream background')
text(s,M,80,936,170,['First light brings','the birds'],72,GREEN,'Headline',bold=True,lh=1.0)
photo(s,'1796753301039-j5b8kk',M,290,936,560,'Photo: Western tanager',fx=0.62,fy=0.4)
photo(s,'1796753301749-8nptej',M,866,460,300,'Photo: Woodhouse scrub-jay',fy=0.3)
photo(s,'1796753140461-m8k4mj',M+476,866,460,300,'Photo: Yellow-rumped warbler',fy=0.45)
text(s,M,1196,760,100,['Tanager, scrub-jay, warbler'],52,INK,'Details')
logo(s,False)
# 3 green, hummingbird nests
s=blank(); rect(s,-3,-3,1086,1356,GREEN,'Green background')
photo(s,'1796754554914-c1wqt1',M,M,936,700,'Photo: Hummingbird chicks in nest',fx=0.55,fy=0.5)
text(s,M,820,936,170,['Hummingbirds nest','in the orchard'],72,CREAM,'Headline',bold=True,lh=1.0)
text(s,M,1010,760,140,['Two chicks wait in a nest','of plant down and spider silk'],52,CREAM,'Details',lh=1.15)
logo(s,True)
# 4 full bleed blossom sunset with deep band top
s=blank()
rect(s,-3,-3,1086,400,DEEP,'Deep green band')
text(s,M,90,936,170,['Blossom','at sundown'],72,CREAM,'Headline',bold=True,lh=1.0)
text(s,M,270,900,70,['Peach blossom on the ranch'],52,CREAM,'Details')
photo(s,'1796754524887-h6jjlc',-3,397,1086,956,'Photo: Peach blossom at sunset',fx=0.6)
logo(s,True)
# 5 cream, coyote sticker + desert photo
s=blank(); rect(s,-3,-3,1086,1356,CREAM,'Cream background')
photo(s,'1796754538622-6c0cew',-3,-3,1086,620,'Photo: Cholla cactus at dusk',fy=0.45)
text(s,M,680,936,170,['Neighbours from','the high desert'],72,SOIL,'Headline',bold=True,lh=1.0)
text(s,M,870,560,140,['A coyote crosses','the grassland'],52,INK,'Details',lh=1.15)
sticker(s,'coyote',540,790,420,0,'Sticker: Coyote')
logo(s,False)
# 6 two-photo collage: path + yurt
s=blank(); rect(s,-3,-3,1086,1356,DEEP,'Deep green background')
photo(s,'1796754548199-5ks2zn',M,M,452,640,'Photo: Brick path with tulips',fy=0.6)
photo(s,'1796754549050-vnv04q',M+484,M,452,640,'Photo: Yurt and lilac',fx=0.45)
text(s,M,790,936,170,['A place to learn','by hand'],72,CREAM,'Headline',bold=True,lh=1.0)
text(s,M,980,800,140,['Gardens, orchards and','classrooms at Synergia Ranch'],52,CREAM,'Details',lh=1.15)
sticker(s,'bullocks-oriole',820,560,200,0,'Sticker: Bullock\'s oriole')
logo(s,True)
# 7 CTA: hill sunset + green band
s=blank()
photo(s,'1796754527302-1bhv38',-3,-3,1086,760,'Photo: Sunset over the hill',fy=0.5)
rect(s,-3,757,1086,596,GREEN,'Green band')
text(s,M,820,936,170,['Learn in person','with us'],72,CREAM,'Headline',bold=True,lh=1.0)
text(s,M,1010,760,140,['Find our next hands-on','workshop'],52,CREAM,'Details',lh=1.15)
sticker(s,'yellow-warbler-flying',760,600,260,0,'Sticker: Yellow warbler')
logo(s,True)
P.save(D+'08-12-2026-santa-fe-in-pictures-v2.pptx')
