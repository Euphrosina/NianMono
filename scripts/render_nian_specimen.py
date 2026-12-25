#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
NianMono 等宽字体样张预览图渲染器
依据《字体预览图（样张）规范》：2 倍图、sRGB PNG、8% 安全边距、
常规单栏五区块顺序固定、共用左边界与基线、标注取自字号阶梯档位。

输出：
  NianMono-specimen-light.png / -dark.png  常规单栏基础样张（浅/深各一版）
  NianMono-weights.png                     对照风 / 双栏对称（Regular 400 vs Bold 700）
  NianMono-code.png                        深色技术风（标签轨 + 反白块 + 页脚台账）
"""
import os, sys, math
from PIL import Image, ImageDraw, ImageFont, ImageCms
from fontTools.ttLib import TTFont

D='/data/workspace/nian/'
FR=D+'fonts/NianMono-Regular.ttf'
FM=D+'fonts/NianMono-Medium.ttf'
FB=D+'fonts/NianMono-Bold.ttf'
OUT=D
ICC=ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes()
SCALE=2; LW=1000; PAD=80; CW=LW-2*PAD; LINE=1.45
STEPS=[10,12,16,24,36,48,72]; DATE='2026-12-25'
THEMES={'light':dict(bg='#FFFFFF',ink='#161514',note='#565A61',hair='#9AA0A8'),
        'dark':dict(bg='#0A0B0D',ink='#F2F3F5',note='#AEB4BD',hair='#8A9099')}
ft=TTFont(FR,lazy=True); CMAP=ft.getBestCmap(); GLYPHS=ft['maxp'].numGlyphs

def T(v): return int(round(v*SCALE))
def F(p,s,raqm=False): return ImageFont.truetype(p,T(s),layout_engine=ImageFont.Layout.RAQM if raqm else ImageFont.Layout.BASIC)
def tw(f,s): return f.getlength(s)/SCALE
def at(d,x,y,s,f,c): d.text((T(x),T(y)),s,font=f,fill=c,anchor='ls')
def snap(v,unit=16*1.45): return int(round(v/unit)*unit)
def cov(s):
    o=''.join(c for c in s if ord(c) in CMAP)
    m=set(s)-set(o)
    if m: print('[warn] 缺字跳过 %d: %s'%(len(m),''.join(sorted(m))[:60]),file=sys.stderr)
    return o
def wrap(s,f,w):
    L,cur,c=[],'',0.0
    for ch in s:
        cw=f.getlength(ch)/SCALE
        if c+cw>w and cur:
            if ch in '，。、：；！？）」』》.,:;!?': cur+=ch;c+=cw;continue
            # 英文单词尽量整体移到下一行，不拆开
            j=len(cur)
            while j>0 and (cur[j-1].isascii() and cur[j-1].isalnum()): j-=1
            if 0<j<len(cur) and (len(cur)-j)<12:
                tail=cur[j:]; L.append(cur[:j]); cur,c=tail,sum(f.getlength(x)/SCALE for x in tail)
                cur+=ch;c+=cw;continue
            L.append(cur);cur,c='',0.0
        cur+=ch;c+=cw
    if cur:L.append(cur)
    return L

# ---------- 内容：只用 cmap 真正覆盖的字 ----------
LAT_U='ABCDEFGHIJKLMNOPQRSTUVWXYZ'; LAT_L='abcdefghijklmnopqrstuvwxyz'
DIG='0123456789'; PUN='!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~'
HAN='的一是在不了有人这中大为上个国我以要他时来用们生到作地于出就分对成会可主发年动同工也能下过子说产种面而方后多定行学法所民得经十三之进着等部度家电力里如水化高自二理起小物现实加量都两体制机当使点从业本去把性好应开它合还因由其些然前外天政四日那社义事平形相全表间样与关各重新线内数正心反你明看原又么利比或但质气第向道命此变条只没结解问意建月公无系军很情者最立代想已通并提直题党程展五果料象员革位入常文总次品式活设及管特件长求老头基资边流路级少图山统接知较将组见计别她手角期根论运农指几九区强放决西被干做必战先回则任取据处队南给色光门即保治北造百规热领七海口东导器压志世金增争济阶油思术极交受联什认六共权收证改清己美再采转更单风切打白教速花带安场身车例真务具万每目至达走积示议声报斗完类八离华名确才科张信节'
TARG='あいうえおかきくけこさしすせそたちつてとアイウエオカキクケコサシスセソΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩΑБВГДЕЖЗИКЛМНОПРСТУФХЦЧШЩЭЮЯ①②③④⑤⑥⑦⑧⑨⑩─│┌┐└┘├┤┬┴┼→←↑↓≠≤≥±×÷∞∑√'
PARA=('等宽字体把每一个字符安放在同一宽度的格子里，让代码、表格与中英文混排都能沿同一条基线对齐。'
 'NianMono 采用 1000 单位的设计网格，半角字符步进 600 单位，全角汉字步进 1200 单位，正好两倍关系，'
 '因此中英混排时列不会错位。家族提供 Regular 400 与 Bold 700 两个静态字重，各自独立绘制，没有伪粗也没有可变轴。'
 '字符覆盖 30912 个码位，含 CJK 统一汉字 20992 个与扩展 A 区 6592 个。'
 '三款文件 cmap 完全一致，GSUB 中唯一的 calt 特性负责 21 组编程连字，把箭头与比较运算符连成一笔，但字符步进保持不变。'
 'The quick brown fox jumps over the lazy dog. 0123456789. 在 16px 正文尺寸下，行距取 1.45 倍，行宽控制在三十到四十五字之间，'
 '用来观察版面色是否均匀、行气是否连贯。')
STEAM={10:'NianMono 等宽字体 Monospace 0123456789 天地玄黄宇宙洪荒',
 12:'NianMono 等宽字体 Monospace 0123456789 天地玄黄',
 16:'NianMono 等宽字体 Monospace 0123',24:'NianMono 等宽字体 0123',
 36:'NianMono 等宽 0123',48:'NianMono 0123',72:'NianMono'}
LIGS=[('->','hyphen_greater.liga'),('-->','hyphen_hyphen_greater.liga'),
 ('=>','equal_greater.liga'),('==>','equal_equal_greater.liga'),
 ('!=','exclam_equal.liga'),('!==','exclam_equal_equal.liga'),
 ('==','equal_equal.liga'),('===','equal_equal_equal.liga'),
 ('>=','greater_equal.liga'),('<=','less_equal.liga'),
 ('<>','less_greater.liga'),('<=>','less_equal_greater.liga'),
 ('<=<','less_equal_less.liga'),('>=>','greater_equal_greater.liga'),
 (':=','colon_equal.liga'),('<|','less_bar.liga'),
 ('|>','bar_greater.liga'),('<|>','less_bar_greater.liga'),
 ('<-','less_hyphen.liga'),('<--','less_hyphen_hyphen.liga'),
 ('<->','less_hyphen_greater.liga')]

# ---------- 常规单栏五区块 ----------
def head(d,th,y):
    x=PAD
    at(d,x,y,'OFFICIAL TYPEFACE SPECIMEN · 基础样张',F(FR,12),th['note'])
    y=snap(y+12*LINE+50.6*0.85)
    at(d,x,y,'NianMono',F(FR,50.6),th['ink'])
    y=snap(y+50.6*0.9+21.3*0.9)
    at(d,x,y,'Regular · 400 · NianMono-Regular.ttf  （另有 Medium 500 / Bold 700）',F(FR,21.3),th['ink'])
    y=snap(y+21.3*LINE+16*0.85)
    at(d,x,y,'Version 1.000  ·  授权未随文件声明（fsType 0）  ·  %s'%DATE,F(FR,16),th['ink'])
    return snap(y+16*LINE)

def charset(d,th,y):
    x=PAD
    at(d,x,y,'01 / 字符集总览  按等宽 em 框对齐 · 半角 1 格 / 全角 2 格 · 仅列字体真正覆盖的字',F(FR,12),th['note'])
    y=snap(y+12*LINE)
    em=26; cell=em*0.6; per=int(CW//cell); row=em*LINE; f=F(FR,em)
    hm=ft['hmtx'].metrics; go=ft.getGlyphOrder()
    def units(ch):
        gn=CMAP.get(ord(ch)); 
        if gn is None: return 1
        aw=hm[gn][0] if isinstance(gn,int) or gn in hm else 600
        return 2 if aw>=1000 else 1
    for nm,cs in [('拉丁大写',LAT_U),('拉丁小写',LAT_L),('数字',DIG),('标点与运算符',PUN),
                  ('中文常用字',HAN[:72]),('目标语言字符',TARG)]:
        c=cov(cs); cells=sum(units(ch) for ch in c); n=math.ceil(cells/per)
        at(d,x,y,'%s / %d 字'%(nm,len(c)),F(FR,10),th['note']); y=snap(y+10*LINE)
        pos=0
        for ch in c:
            u=units(ch)
            if pos+u>per: y+=row; pos=0
            at(d,x+pos*cell,y+em*1.02,ch,f,th['ink'])
            pos+=u
        y+=row+10
    return snap(y)

def steps(d,th,y):
    x=PAD
    at(d,x,y,'02 / 字号阶梯  10 · 12 · 16 · 24 · 36 · 48 · 72  行距 = 本字号 × 1.45',F(FR,12),th['note'])
    y=snap(y+12*LINE)
    for i,s in enumerate(STEPS):
        f=F(FR,s); txt=cov(STEAM[s])
        while txt and tw(f,txt)>CW-70: txt=txt[:-1]
        at(d,x,y,txt,f,th['ink'])
        ls=STEPS[max(0,i-2)]; tag='%d px'%s
        at(d,LW-PAD-tw(F(FR,ls),tag),y,tag,F(FR,ls),th['note'])
        y=y+s*LINE
    return snap(y)

def para(d,th,y):
    x=PAD
    at(d,x,y,'03 / 段落样本  行宽 30–45 字 · 16px · 行距 1.45',F(FR,12),th['note'])
    y=snap(y+12*LINE)
    f=F(FR,16); txt=cov(PARA)
    for ln in wrap(txt,f,36*16):
        at(d,x,y,ln,f,th['ink']); y+=16*LINE
    return snap(y)

def detail(d,th,y):
    x=PAD
    at(d,x,y,'04 / 细节特写  真实轮廓 · 非替代稿',F(FR,12),th['note'])
    y=snap(y+12*LINE)
    SZ=300; f=F(FR,SZ); xs=[PAD,PAD+240,PAD+560]; top=y; base=top+SZ*0.86
    for i,ch in enumerate(['A','永','g']):
        at(d,xs[i],base,ch,f,th['ink'])
    pts=[('字腔 / counter',.46,.44,0),('收笔角度 / terminal',.78,.82,1),('笔画端点 / stroke end',.14,.20,2)]
    for i,(pn,fx,fy,slot) in enumerate(pts):
        px,py=xs[i]+200*fx,top+SZ*fy; ly=top+SZ+36+slot*12*LINE
        d.line([(T(px),T(py)),(T(px+26),T(ly-8))],fill=th['hair'],width=T(0.8))
        d.ellipse([(T(px-2.5),T(py-2.5)),(T(px+2.5),T(py+2.5))],fill=th['hair'])
        at(d,min(px+28,LW-PAD-180),ly,pn,F(FR,12),th['note'])
    y=snap(top+SZ+36+12*LINE*4)
    cap=('展示字号 300 逻辑 px / 600 成品 px；真实轮廓，非替代稿；标注 12px，取自字号阶梯标注档位。'
         '半角步进 600 / 全角步进 1200 单位（1000 upm），中英混排列位对齐。')
    for ln in wrap(cap,F(FR,12),CW):
        at(d,x,y,ln,F(FR,12),th['note']); y+=12*LINE
    return snap(y)

def ledger(d,th,y,extra='01'):
    at(d,PAD,y,'v1.000 · %d glyphs · 30912 codepoints · 授权未随文件声明（fsType 0） · build nianmono-20261225-%s'%(GLYPHS,extra),F(FR,10),th['note'])
    return snap(y+10*LINE)

def render_base(theme):
    th=THEMES[theme]
    def draw(img):
        d=ImageDraw.Draw(img); y=PAD
        y=head(d,th,y); y=snap(y+16*LINE)
        y=charset(d,th,y); y=snap(y+16*LINE)
        y=steps(d,th,y); y=snap(y+16*LINE)
        y=para(d,th,y); y=snap(y+16*LINE)
        y=detail(d,th,y); y=snap(y+16*LINE)
        y=ledger(d,th,y)
        return y+PAD
    H=draw(Image.new('RGB',(T(LW),T(3600)),th['bg']))
    assert H<=3240,'单段超过三屏: %d'%H
    img=Image.new('RGB',(T(LW),T(H)),th['bg']); draw(img)
    p=OUT+'NianMono-specimen-%s.png'%theme
    img.save(p,'PNG',dpi=(144,144),icc_profile=ICC)
    print(p,img.size,'逻辑 %d×%d'%(LW,H))

# ---------- 对照风 / 双栏对称 ----------
def render_weights():
    th=THEMES['light']; colw=CW/2.5; gap=colw/2; X2=PAD+colw+gap
    def draw(img):
        d=ImageDraw.Draw(img); y=PAD
        at(d,PAD,y,'OFFICIAL SPECIMEN · 对照风 / 双栏对称 · 字重对照',F(FR,12),th['note'])
        y=snap(y+12*LINE+50.6*0.85)
        at(d,PAD,y,'NianMono',F(FR,50.6),th['ink'])
        y=snap(y+50.6*0.9+16*0.85)
        at(d,PAD,y,'Weight comparison · v1.000 · %s'%DATE,F(FR,16),th['ink'])
        y=snap(y+16*LINE+16*LINE)
        at(d,PAD,y,'Regular 400 · NianMono-Regular.ttf',F(FR,12),th['note'])
        at(d,X2,y,'Bold 700 · NianMono-Bold.ttf',F(FB,12),th['note'])
        y=snap(y+12*LINE)
        for i,s in enumerate(STEPS):
            f1,f2=F(FR,s),F(FB,s); txt=cov(STEAM[s])
            while txt and tw(f1,txt)>colw-40: txt=txt[:-1]
            at(d,PAD,y,txt,f1,th['ink']); at(d,X2,y,txt,f2,th['ink'])
            y=y+s*LINE
        y=snap(y+12*LINE)
        at(d,PAD,y,'两栏各对齐本栏左边界与基线 · 栏距 = 半个栏宽 · 真实轮廓 · 半角 600 / 全角 1200',F(FR,10),th['note'])
        y=snap(y+10*LINE+16*LINE); y=ledger(d,th,y,'02')
        return y+PAD
    H=draw(Image.new('RGB',(T(LW),T(2600)),th['bg']))
    img=Image.new('RGB',(T(LW),T(H)),th['bg']); draw(img)
    p=OUT+'NianMono-weights.png'; img.save(p,'PNG',dpi=(144,144),icc_profile=ICC)
    print(p,img.size,'逻辑 %d×%d'%(LW,H))

# ---------- 深色技术风 ----------
TECH=dict(bg='#0D1117',ink='#E6EDF3',note='#A6B0BC',hair='#7D8894',acc='#58D3A0',block='#161B22')
def render_code():
    th=TECH; COL=CW/12; TRACK=2*COL; CX=PAD+TRACK+COL/6; RW=CW-TRACK-COL/6
    def draw(img):
        d=ImageDraw.Draw(img); y=PAD
        at(d,PAD,y,'OFFICIAL SPECIMEN · 深色技术风 · 等宽与编程字体',F(FR,12),th['note'])
        y=snap(y+12*LINE+50.6*0.85)
        at(d,PAD,y,'NianMono / Code',F(FR,50.6),th['ink'])
        y=snap(y+50.6*0.9+16*0.85)
        at(d,PAD,y,'Regular 400 · 1000 upm · 半角 600 / 全角 1200 · calt 21 组连字 · v1.000 · %s'%DATE,F(FR,16),th['ink'])
        y=snap(y+16*LINE+16*LINE)
        # 标签轨区块 01：连字对照（BASIC 无 calt / RAQM 有 calt）
        at(d,PAD,y,'01',F(FB,28.4),th['acc']); at(d,PAD,y+28.4*0.95,'编程连字',F(FR,12),th['ink'])
        at(d,PAD,y+28.4*0.95+12*LINE,'calt · 21 组',F(FR,10),th['note'])
        at(d,CX,y,'字符序列 / calt off（BASIC） → calt on（RAQM）。连字不改变字符步进，列位仍对齐。',F(FR,12),th['note'])
        y=snap(y+12*LINE+10)
        s=24; f0=F(FR,s,False); f1=F(FR,s,True); lw=4*s*0.6
        for seq,gn in LIGS:
            at(d,CX,y,seq,f0,th['note'])
            at(d,CX+lw+20,y,'→',f0,th['hair'])
            at(d,CX+lw+60,y,seq,f1,th['ink'])
            # 字形名标签：比正文低两级（24 → 12），取阶梯档位
            at(d,CX+lw+60+4*s*0.6+24,y,gn,F(FR,12),th['note'])
            y+=s*LINE
        y=snap(y+16*LINE)
        # 标签轨区块 02：代码块（等宽对齐实证）
        at(d,PAD,y,'02',F(FB,28.4),th['acc']); at(d,PAD,y+28.4*0.95,'列位对齐',F(FR,12),th['ink'])
        at(d,PAD,y+28.4*0.95+12*LINE,'MONOSPACE GRID',F(FR,10),th['note'])
        code=['fn render(glyph: &str) -> String {','    let width = if is_cjk(glyph) { 1200 } else { 600 };',
              '    // 中文字符步进 1200 = 2 × 半角 600','    format!("{:>4}  {}  {}", width, glyph, "NianMono")','}',
              'const LIGATURES: [&str; 21] = ["->", "=>", "!=", "==", "===", ">="];',
              '中文等宽字体样张  ABCDEFGHIJKLMN  0123456789','ＡＢＣ１２３  ← 全角与半角沿同一基线']
        cs=16; cf=F(FR,cs)
        for ln in code:
            at(d,CX,y,cov(ln),cf,th['ink']); y+=cs*LINE
        y=snap(y+16*LINE)
        # 反白块：块外左边与正文左边界对齐，10 / 12 各一行，块高 ≥ 3 行高
        h=3*12*LINE+24; BX=CX
        d.rectangle([(T(BX),T(y)),(T(BX+RW*0.86),T(y+h))],fill='#F2F3F5')
        yy=y+12*LINE
        for ss in (10,12):
            txt=cov('NianMono 等宽字体 Monospace 0123456789 天地玄黄宇宙洪荒 中文等宽')
            ff=F(FR,ss)
            while txt and tw(ff,txt)>RW*0.86-24: txt=txt[:-1]
            at(d,BX+12,yy,txt,ff,'#0D1117'); yy+=ss*LINE
        at(d,BX+12,y+h-10,'反白块 · 最小两档 10 / 12 · 块外左边与正文左边界对齐',F(FR,10),'#565E66')
        y=snap(y+h+16*LINE)
        at(d,PAD,y,'最小字重 Regular 400（另有 Medium 500 / Bold 700）· 反白样本与正文同页 · 单色强调 #58D3A0',F(FR,10),th['note'])
        y=snap(y+10*LINE+16*LINE)
        at(d,PAD,y,'v1.000 · %d glyphs · 30912 codepoints · 3 weights · 1 feature (calt) · build nianmono-20261225-03'%GLYPHS,F(FR,10),th['note'])
        return y+PAD
    H=draw(Image.new('RGB',(T(LW),T(3400)),th['bg']))
    assert H<=3240,'单段超过三屏: %d'%H
    img=Image.new('RGB',(T(LW),T(H)),th['bg']); draw(img)
    p=OUT+'NianMono-code.png'; img.save(p,'PNG',dpi=(144,144),icc_profile=ICC)
    print(p,img.size,'逻辑 %d×%d'%(LW,H))

# ---------- 三字重对照卡：瑞士网格（主）+ 标签轨 / 阶梯递进 ----------
def render_weights3():
    th=THEMES['light']
    COL=CW/12; TRACK=2*COL; CX=PAD+TRACK; RW=CW-TRACK
    W={400:FR,500:FM,700:FB}
    NAME={400:'Regular 400  ·  NianMono-Regular.ttf',
          500:'Medium 500  ·  NianMono-Medium.ttf',
          700:'Bold 700  ·  NianMono-Bold.ttf'}
    TXT=cov('NianMono 等宽字体 Monospace 0123456789 中文等宽')
    def draw(img):
        d=ImageDraw.Draw(img); y=PAD
        at(d,PAD,y,'OFFICIAL SPECIMEN · 瑞士网格 · 三字重对照',F(FR,12),th['note'])
        y=snap(y+12*LINE+50.6*0.85)
        at(d,PAD,y,'NianMono / 3 Weights',F(FR,50.6),th['ink'])
        y=snap(y+50.6*0.9+16*0.85)
        at(d,PAD,y,'Regular 400  ·  Medium 500  ·  Bold 700      v1.000  ·  %s'%DATE,F(FR,16),th['ink'])
        y=snap(y+16*LINE+16*LINE)
        at(d,CX,y,'同文阶梯：每档字号下三行并置，行距 = 本字号 × 1.45；标注 10px，取自字号阶梯最低档。',F(FR,12),th['note'])
        y=snap(y+12*LINE+10)
        for ss in STEPS:
            at(d,PAD,y,'%d px'%ss,F(FR,12),th['note'])
            at(d,PAD,y+12*LINE,'STEP %d/7'%(STEPS.index(ss)+1),F(FR,10),th['note'])
            for w in [400,500,700]:
                at(d,CX,y,NAME[w],F(FR,10),th['note'])
                y+=10*LINE
                fw=F(W[w],ss); txt=TXT
                while txt and tw(fw,txt)>RW-20: txt=txt[:-1]
                at(d,CX,y,txt,fw,th['ink'])
                y+=ss*LINE
            y+=12
        y=snap(y+16*LINE)
        at(d,PAD,y,'三个字重均为独立轮廓 · cmap 完全一致（30912 码位）· 步进 600 / 1200 · 静态字体，无可变轴',F(FR,10),th['note'])
        y=snap(y+10*LINE+16*LINE)
        at(d,PAD,y,'v1.000 · %d glyphs · 30912 codepoints · 3 weights · build nianmono-20261225-3w01'%GLYPHS,F(FR,10),th['note'])
        return y+PAD
    H=draw(Image.new('RGB',(T(LW),T(3600)),th['bg']))
    assert H<=3240,'单段超过三屏: %d'%H
    img=Image.new('RGB',(T(LW),T(H)),th['bg']); draw(img)
    pth=OUT+'NianMono-weights-3.png'; img.save(pth,'PNG',dpi=(144,144),icc_profile=ICC)
    print(pth,img.size,'逻辑 %d×%d'%(LW,H))

if __name__=='__main__':
    render_base('light'); render_base('dark'); render_weights(); render_code(); render_weights3()
