#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
NianMono 16:9 杂志跨页三字重对照
风格：编辑风（主，十二栏栅格 / 细线分栏 / 大标题 + 层级靠字号与留白）
      + 纸样风（辅助，#F5F1E8 暖白牛皮纸 + 极轻颗粒）
配色：Claude 风格 —— 珊瑚橙 #D97757 为唯一强调色，深棕黑正文，暖灰棕标注
版式：三栏分栏（各栏贴栏线）+ 标签轨式栏头 + 页脚台账
精确基线推进，杜绝文字重叠；2 倍图 / 2400×1350 / sRGB PNG / 8% 安全边距
"""
import math, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageCms
from fontTools.ttLib import TTFont

D='/data/workspace/nian/'
FR=D+'fonts/NianMono-Regular.ttf'
FM=D+'fonts/NianMono-Medium.ttf'
FB=D+'fonts/NianMono-Bold.ttf'
ICC=ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes()
SCALE=2; LW=1200; LH=675; PAD=96; CW=LW-2*PAD; CH=LH-2*PAD
COL=CW/12; LINE=1.45; DATE='2026-12-25'
# Claude 风格配色
PAPER='#F5F1E8'; INK='#26241F'; NOTE='#6B6459'; RULE='#C9BFAE'; ACC='#D97757'
ft=TTFont(FR,lazy=True); CMAP=ft.getBestCmap(); GLYPHS=ft['maxp'].numGlyphs

def T(v): return int(round(v*SCALE))
def F(p,s): return ImageFont.truetype(p,T(s))
def tw(f,s): return f.getlength(s)/SCALE
def at(d,x,y,s,f,c): d.text((T(x),T(y)),s,font=f,fill=c,anchor='ls')
def rect(d,x0,y0,x1,y1,c): d.rectangle([(T(x0),T(y0)),(T(x1),T(y1))],fill=c)
def hr(d,x0,x1,y,c=RULE,w=0.8): d.line([(T(x0),T(y)),(T(x1),T(y))],fill=c,width=T(w))
def vr(d,x,y0,y1,c=RULE,w=0.8): d.line([(T(x),T(y0)),(T(x),T(y1))],fill=c,width=T(w))
def cov(s):
    o=''.join(c for c in s if ord(c) in CMAP)
    m=set(s)-set(o)
    if m: print('[warn] 缺字跳过:',''.join(sorted(m))[:60],file=sys.stderr)
    return o
def wrap(s,f,w):
    L,cur,c=[],'',0.0
    for ch in s:
        cw=f.getlength(ch)/SCALE
        if c+cw>w and cur:
            if ch in '，。、：；！？）」』》.,:;!?': cur+=ch;c+=cw;continue
            # 英文单词与数字串整体移到下一行，不拆开（避免 1200 断成 120 / 0）
            j=len(cur)
            while j>0 and (cur[j-1].isascii() and cur[j-1].isalnum()): j-=1
            if 0<j<len(cur) and (len(cur)-j)<12:
                tail=cur[j:]; L.append(cur[:j]); cur,c=tail,sum(f.getlength(x)/SCALE for x in tail)
                cur+=ch;c+=cw;continue
            L.append(cur);cur,c='',0.0
        cur+=ch;c+=cw
    if cur:L.append(cur)
    return L

WEIGHTS=[(400,FR,'Regular 400','NianMono-Regular.ttf'),
         (500,FM,'Medium 500','NianMono-Medium.ttf'),
         (700,FB,'Bold 700','NianMono-Bold.ttf')]
SAMPLE='NianMono 0123'
ZH='等宽字体'
PARA=('等宽字体把字符安放在同一宽度的格子里。NianMono 半角步进 600、全角 1200，'
      '中英混排时列位不会错位。三个字重各自独立绘制，没有伪粗，也没有可变轴。')

def draw(d):
    y=PAD
    # ---------- 刊头：字号 1.333 等比 12 / 16 / 21.3 / 28.4 / 37.9 / 50.6 ----------
    at(d,PAD,y+12*0.82,'CLIPPING No. 09  ·  三字重对照  ·  编辑风 / 纸样风',F(FR,12),NOTE)
    y+=12*LINE+6
    hr(d,PAD,PAD+CW,y,INK,1.2); y+=12
    head_top=y
    # 刊头左右分栏：左 6 栏标题区，右 6 栏杂志导语（standfirst），细线分隔
    LX=PAD+6*COL; LWIDTH=PAD+CW-LX
    vr(d,LX-COL/3,head_top,head_top+132,RULE,0.8)
    at(d,PAD,y+50.6*0.82,'NianMono',F(FR,50.6),INK)
    y+=50.6*1.10
    at(d,PAD,y+28.4*0.82,'/ 3 Weights',F(FR,28.4),INK)
    y+=28.4*1.18
    at(d,PAD,y+16*0.82,'Regular 400  ·  Medium 500  ·  Bold 700',F(FR,16),ACC)
    y+=16*1.25
    at(d,PAD,y+12*0.82,'v1.000 · 授权未随文件声明（fsType 0） · %s'%DATE,F(FR,12),NOTE)
    y+=12*LINE+8
    # 导语：与标题区并排，不与之共用基线，避免重叠；行宽约 33 字
    lf=F(FR,12); ly=head_top+12*0.84
    for ln in wrap(cov(PARA),lf,LWIDTH):
        at(d,LX,ly,ln,lf,NOTE)
        ly+=12*LINE
    at(d,LX,ly+6,'编辑风 · 纸样风 · Claude 配色 · 十二栏栅格',F(FR,10),NOTE)
    hr(d,PAD,PAD+CW,y,INK,1.2); y+=16
    # ---------- 三栏分栏（十二栏，每栏 4 栏宽；细线分栏为编辑风专属结构线） ----------
    C4=COL*4; XS=[PAD, PAD+C4+8, PAD+2*(C4+8)]
    INNER=C4-24
    body_top=y; FOOT=LH-PAD-22
    for j,(w,path,nm,fn) in enumerate(WEIGHTS):
        x=XS[j]
        if j>0: vr(d,x-4,body_top,FOOT-6,RULE,0.8)
        yy=body_top
        # 栏头：编号 + 字重名 + 真实文件名（标注 10 / 12，取自字号阶梯标注档位）
        at(d,x,yy+10*0.82,'0%d / WEIGHT'%(j+1),F(FR,10),NOTE)
        yy+=10*LINE+2
        at(d,x,yy+21.3*0.82,nm,F(path,21.3),INK)
        yy+=21.3*1.12
        at(d,x,yy+10*0.82,fn,F(FR,10),NOTE)
        yy+=10*LINE+10
        # 大样张 28.4px 两行，行距按本字号 × 1.45
        for smp in [cov(SAMPLE),cov(ZH)]:
            ff=F(path,28.4); txt=smp
            while txt and tw(ff,txt)>INNER: txt=txt[:-1]
            at(d,x,yy+28.4*0.84,txt,ff,INK)
            yy+=28.4*LINE
        yy+=8
        hr(d,x,x+INNER,yy,RULE,0.8); yy+=10
        # 字号阶梯 12 / 16 / 24，每级行距按本级 × 1.45 单独算
        at(d,x,yy+10*0.82,'TYPE SCALE  /  12 · 16 · 24',F(FR,10),NOTE)
        yy+=10*LINE+4
        for ss in [12,16,24]:
            txt=cov('Monospace 0123' if ss<24 else 'Mono 0123')
            ff=F(path,ss)
            while txt and tw(ff,txt)>INNER-40: txt=txt[:-1]
            at(d,x,yy+ss*0.84,txt,ff,INK)
            tag='%d'%ss
            at(d,x+INNER-tw(F(FR,10),tag),yy+ss*0.84,tag,F(FR,10),NOTE)
            yy+=ss*LINE
        assert yy<=FOOT-6,'第 %d 栏溢出安全区: %.1f > %.1f'%(j+1,yy,FOOT-6)
    # ---------- 页脚台账（10px 单行，不换行） ----------
    y=LH-PAD
    hr(d,PAD,PAD+CW,y-22,RULE,0.8)
    at(d,PAD,y,'v1.000 · %d glyphs · 30912 codepoints · 3 weights · calt 21 组 · 授权未随文件声明（fsType 0） · build nianmono-20261225-mag01'%GLYPHS,F(FR,10),NOTE)
    return y

def build(probe=False):
    img=Image.new('RGB',(T(LW),T(LH)),PAPER)
    a=np.asarray(img).astype(np.int16)
    a=np.clip(a+np.random.default_rng(19).integers(-2,3,size=a.shape[:2])[...,None],0,255).astype(np.uint8)
    img=Image.fromarray(a,'RGB')
    d=ImageDraw.Draw(img); draw(d)
    return img

if __name__=='__main__':
    img=build()
    out=D+'NianMono-magazine-16x9.png'
    img.save(out,'PNG',dpi=(144,144),icc_profile=ICC)
    print(out,img.size,'逻辑 %d×%d 16:9'%(LW,LH))
