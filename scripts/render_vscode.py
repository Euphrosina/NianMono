#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
NianMono 编辑器风格对比排版样张
风格：深色技术风（VSCode Dark+ 经典配色，语法高亮为内容语义着色）+ 对照风（并置，栏距半个栏宽）
版式：双栏对称 / 三栏并置 + 标签轨（EXPLORER 侧栏）+ 页脚台账（合计三项）
浅色 hover 卡兼顾浅底反差检验；整页深底浅字即反白样本与正文同页，故出单版。

    python scripts/render_vscode.py            # 生成双栏与三栏两版
    python scripts/render_vscode.py --cols 3   # 仅三栏
"""
import re, sys
from PIL import Image, ImageDraw, ImageFont, ImageCms
from fontTools.ttLib import TTFont

D='/data/workspace/nian/'
FR=D+'fonts/NianMono-Regular.ttf'
FM=D+'fonts/NianMono-Medium.ttf'
FB=D+'fonts/NianMono-Bold.ttf'
ICC=ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes()
SCALE=2; LW=1200; PAD=96; CW=LW-2*PAD
COL=CW/12; TRACK=2*COL; CX=PAD+TRACK; AREA=CW-TRACK
DATE='2026-12-25'
ft=TTFont(FR,lazy=True); CMAP=ft.getBestCmap(); GLYPHS=ft['maxp'].numGlyphs

C=dict(canvas='#0D1117', win='#3C3C3C', tabbar='#2D2D2D', tab='#1E1E1E', side='#252526',
 editor='#1E1E1E', border='#3C3C3C', status='#007ACC', status_text='#FFFFFF',
 text='#D4D4D4', lineno='#9DA3AB', muted='#9DA3AB', comment='#6A9955',
 keyword='#569CD6', control='#C586C0', string='#CE9178', number='#B5CEA8',
 function='#DCDCAA', type='#4EC9B0', variable='#9CDCFE', constant='#4FC1FF',
 punct='#D4D4D4', current='#2A2D2E', accent='#007ACC', hover='#F3F3F3',
 hover_text='#1E1E1E', hover_muted='#565E66')

def T(v): return int(round(v*SCALE))
def F(p,s,raqm=True):
    return ImageFont.truetype(p,T(s),layout_engine=ImageFont.Layout.RAQM if raqm else ImageFont.Layout.BASIC)
def tw(f,s): return f.getlength(s)/SCALE
def at(d,x,y,s,f,c): d.text((T(x),T(y)),s,font=f,fill=c,anchor='ls')
def rect(d,x0,y0,x1,y1,c): d.rectangle([(T(x0),T(y0)),(T(x1),T(y1))],fill=c)
def line(d,x0,y0,x1,y1,c,w=0.8): d.line([(T(x0),T(y0)),(T(x1),T(y1))],fill=c,width=T(w))
def cov(s):
    o=''.join(c for c in s if ord(c) in CMAP)
    m=set(s)-set(o)
    if m: print('[warn] 缺字跳过:',''.join(sorted(m))[:60],file=sys.stderr)
    return o

TOK=re.compile(r'(//[^\n]*|"(?:[^"\\]|\\.)*"|\d+[A-Za-z0-9_]*|[A-Za-z_][A-Za-z0-9_]*|[\u3400-\u9fff]+|[^\w\s]+|\s+)')
KW={'const','fn','pub','let','mut','struct','impl','use','as','where','static','self','Self','type','mod','crate'}
CTRL={'if','else','match','return','for','in','while','loop','break','continue'}
LITERAL={'true','false','None','Some'}
def highlight(src):
    out=[]; prev=None; expect_fn=False
    for m in TOK.finditer(src):
        t=m.group(0)
        if t.startswith('//'): col=C['comment']
        elif t.startswith('"'): col=C['string']
        elif t.isdigit() or re.match(r'^\d+[A-Za-z0-9_]*$',t): col=C['number']
        elif re.match(r'^[A-Za-z_]',t):
            if expect_fn: col=C['function']; expect_fn=False
            elif t in LITERAL: col=C['keyword']
            elif prev=='.': col=C['function']
            elif t in CTRL: col=C['control']
            elif t in KW: col=C['keyword']
            elif t.isupper() and t.isalpha(): col=C['constant']
            elif t[0].isupper(): col=C['type']
            else: col=C['variable']
            if t=='fn': expect_fn=True
        elif re.match(r'^[\u3400-\u9fff]',t): col=C['text']
        elif t.strip()=='': col=C['text']
        else: col=C['punct']
        out.append((t,col))
        if t.strip(): prev=t
    return out

CODE_LINES=[
 '// NianMono | 等宽样张',
 'const HALF: u32 = 600;',
 'const FULL: u32 = 1200;',
 '',
 'fn adv(ch: char) -> u32 {',
 '  match is_cjk(ch) {',
 '    true => FULL,',
 '    false => HALF,',
 '  }',
 '}',
 '',
 'fn is_cjk(ch: char) -> bool {',
 '  (ch as u32) >= 0x4E00',
 '}',
 '',
 'fn cols(s: &str) -> u32 {',
 '  s.chars().map(adv).sum()',
 '}',
 '',
 'fn label(w: u32) -> &str {',
 '  match w {',
 '    500 => "Medium 500",',
 '    700 => "Bold 700",',
 '    400 => "Regular 400",',
 '    _   => "NianMono",',
 '  }',
 '}',
 '',
 '// -> => != == >= <= <>',
]

WEIGHTS=[(400,FR,'REGULAR 400','NianMono-Regular.ttf'),
         (500,FM,'MEDIUM 500','NianMono-Medium.ttf'),
         (700,FB,'BOLD 700','NianMono-Bold.ttf')]

def render(cols):
    use=WEIGHTS[:2] if cols==2 else WEIGHTS
    if cols==2: use=[WEIGHTS[0],WEIGHTS[2]]
    colw=AREA/(cols+1)                  # 栏距 = 半个栏宽 => AREA = cols*colw + (cols-1)*colw/2
    gap=colw/2
    xs=[CX+j*(colw+gap) for j in range(cols)]
    CODE=16 if cols==2 else 12
    GUT=32 if cols==2 else 16
    LH=CODE*1.45
    def draw(d):
        rect(d,PAD,PAD,LW-PAD,PAD+34,C['win'])
        for i,cc in enumerate(['#FF5F57','#FEBC2E','#28C840']):
            cx,cy=PAD+18+i*18,PAD+17
            d.ellipse([(T(cx-5),T(cy-5)),(T(cx+5),T(cy+5))],fill=cc)
        at(d,PAD+92,PAD+17+10*0.35,'NianMono — specimen.rs',F(FR,10),'#CCCCCC')
        y=PAD+34
        rect(d,PAD,y,LW-PAD,y+36,C['tabbar'])
        rect(d,PAD,y,PAD+colw*0.85,y+36,C['tab'])
        line(d,PAD,y+35,PAD+colw*0.85,y+35,C['accent'],2)
        at(d,PAD+16,y+18+12*0.35,'specimen.rs',F(FR,12),C['text'])
        at(d,PAD+colw*0.85+16,y+18+12*0.35,'Cargo.toml',F(FR,12),C['muted'])
        y+=36; top=y
        SIDE_H=(22+12*1.45+10)+len(CODE_LINES)*LH+16+(3*12*1.45+16)+16+(10*1.45+16)
        rect(d,PAD,y,PAD+TRACK,y+SIDE_H,C['side'])
        at(d,PAD+14,y+22,'EXPLORER',F(FR,12),C['text'])
        at(d,PAD+14,y+22+12*1.45,'OPEN EDITORS',F(FR,10),C['muted'])
        at(d,PAD+14,y+22+12*1.45+10*1.45,'specimen.rs',F(FR,10),C['text'])
        at(d,PAD+14,y+22+12*1.45+10*1.45+10*1.45,'NIANMONO',F(FR,10),C['muted'])
        yy=y+22+12*1.45+10*1.45*3+10
        for nm in (['fonts','  NianMono-Regular.ttf','  NianMono-Medium.ttf',
                    '  NianMono-Bold.ttf','scripts','specimens','Cargo.toml'] if cols==3 else
                   ['fonts','  NianMono-Regular.ttf','  NianMono-Bold.ttf',
                    'scripts','specimens','Cargo.toml']):
            at(d,PAD+14,yy,nm,F(FR,10),C['text'] if not nm.endswith('.ttf') else C['variable'])
            yy+=10*1.45
        # 栏头：每栏都标字重名与真实文件名
        for j,(w,path,nm,fn) in enumerate(use):
            ff=F(path,12); x=xs[j]
            at(d,x,y+22,nm,ff,C['text'])
            at(d,x,y+22+12*1.45,fn,F(FR,10),C['muted'])
        y=y+22+12*1.45*2+10
        lnfont=F(FR,10 if cols==3 else 12)
        fonts=[F(path,CODE) for w,path,nm,fn in use]
        for i,src in enumerate(CODE_LINES):
            base=y+i*LH
            if i==12:
                for x in xs: rect(d,x,base-CODE*0.86,x+colw,base+CODE*0.28,C['current'])
            no='%2d'%(i+1)
            for x in xs: at(d,x+GUT-4-tw(lnfont,no),base,no,lnfont,C['lineno'])
            for j,x in enumerate(xs):
                xx=x+GUT
                for tok,col in highlight(src):
                    at(d,xx,base,tok,fonts[j],col)
                    xx+=tw(fonts[j],tok)
        y=y+len(CODE_LINES)*LH+16
        hh=3*12*1.45+16
        hw=colw*1.7 if cols==2 else colw*2.4
        rect(d,CX,y,CX+hw,y+hh,C['hover'])
        for ss,k in [(10,1),(12,2)]:
            txt=cov('NianMono 等宽字体 Monospace 0123456789 天地玄黄宇宙洪荒')
            ff=F(FR,ss)
            while txt and tw(ff,txt)>hw-24: txt=txt[:-1]
            at(d,CX+12,y+12*1.45*k,txt,ff,C['hover_text'])
        at(d,CX+12,y+hh-10,'浅色 hover 卡 · 10 / 12 两档 · 兼顾浅底反差检验',F(FR,10),C['hover_muted'])
        y=y+hh+16
        at(d,CX,y,'各栏对齐本栏左边界与基线 · 栏距 = 半个栏宽 · 半角 600 / 全角 1200 · calt 21 组'
           if cols==3 else '两栏各对齐本栏左边界与基线 · 栏距 = 半个栏宽（对照风专属）· 半角 600 / 全角 1200 · calt 21 组',
           F(FR,10),C['muted'])
        y+=10*1.45+16
        rect(d,PAD,y,LW-PAD,y+24,C['status'])
        st='Ln 13, Col 3    Spaces: 4    UTF-8    LF    Rust    '
        st+='NianMono Regular 400 / Medium 500 / Bold 700' if cols==3 else 'NianMono Regular 400 / Bold 700'
        at(d,PAD+12,y+12+10*0.35,st,F(FR,10),C['status_text'])
        y+=24
        line(d,PAD,y,LW-PAD,y,C['border'],1)
        y+=20
        tag='3w01' if cols==3 else 'vscode01'
        at(d,PAD,y,'v1.000  ·  %d glyphs  ·  30912 codepoints  ·  授权未随文件声明（fsType 0）  ·  build nianmono-20261225-%s'%(GLYPHS,tag),
           F(FR,10),C['muted'])
        return y+10*1.45+PAD
    H=draw(ImageDraw.Draw(Image.new('RGB',(T(LW),T(3600)),C['canvas'])))
    assert H<=3240,'单段超过三屏: %d'%H
    img=Image.new('RGB',(T(LW),T(H)),C['canvas']); draw(ImageDraw.Draw(img))
    out=D+('NianMono-vscode.png' if cols==3 else 'NianMono-vscode-2col.png')
    img.save(out,'PNG',dpi=(144,144),icc_profile=ICC)
    print(out,img.size,'逻辑 %d×%d'%(LW,H))

if __name__=='__main__':
    arg=sys.argv[1:] 
    if '--cols' in arg:
        render(int(arg[arg.index('--cols')+1]))
    else:
        render(2); render(3)
