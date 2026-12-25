#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
NianMono 16:10 字体样张：浅 / 深分屏对照 · 三字重详解 · 编辑推荐
风格：编辑风（主，十二栏栅格 / 细线分栏 / 层级靠字号与留白）
      + 纸样风（辅助，暖白牛皮纸 + 极轻颗粒）
配色：Claude 风格，珊瑚橙 #D97757 为唯一强调色；浅区牛皮纸 / 深区暖调近黑
版式：双栏对称（左右并置，各标名称）+ 标签轨式栏目头 + 页脚台账
单图内左浅右深同文对照，兼顾小字号与反白检验；2 倍图 2400×1500 / sRGB PNG / 8% 安全边距
"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageCms
from fontTools.ttLib import TTFont

D='/data/workspace/nian/'
FR=D+'fonts/NianMono-Regular.ttf'
FM=D+'fonts/NianMono-Medium.ttf'
FB=D+'fonts/NianMono-Bold.ttf'
ICC=ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes()
SCALE=2; LW=1200; LH=750; PAD=96; CW=LW-2*PAD   # 16:10，成品 2400×1500
COL=CW/12; MID=LW/2; DATE='2026-12-25'

PAPER='#F5F1E8'; DARK='#201E1A'
INK='#26241F'; NOTE='#6B6459'; RULE='#C9BFAE'
DINK='#F2EFE9'; DNOTE='#ADA69A'; DRULE='#474038'
ACC='#D97757'; ACC_D='#E89172'
BAR='#26241F'

ft=TTFont(FR,lazy=True); CMAP=ft.getBestCmap(); GLYPHS=ft['maxp'].numGlyphs

def T(v): return int(round(v*SCALE))
def F(p,s,raqm=False):
    return ImageFont.truetype(p,T(s),layout_engine=ImageFont.Layout.RAQM if raqm else ImageFont.Layout.BASIC)
def tw(f,s): return f.getlength(s)/SCALE
def at(d,x,y,s,f,c): d.text((T(x),T(y)),s,font=f,fill=c,anchor='ls')
def rect(d,x0,y0,x1,y1,c): d.rectangle([(T(x0),T(y0)),(T(x1),T(y1))],fill=c)
def hr(d,x0,x1,y,c,w=0.8): d.line([(T(x0),T(y)),(T(x1),T(y))],fill=c,width=T(w))
def vr(d,x,y0,y1,c,w=0.8): d.line([(T(x),T(y0)),(T(x),T(y1))],fill=c,width=T(w))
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
            j=len(cur)
            while j>0 and (cur[j-1].isascii() and cur[j-1].isalnum()): j-=1
            if 0<j<len(cur) and (len(cur)-j)<12:
                tail=cur[j:]; L.append(cur[:j]); cur,c=tail,sum(f.getlength(x)/SCALE for x in tail)
                cur+=ch;c+=cw;continue
            L.append(cur);cur,c='',0.0
        cur+=ch;c+=cw
    if cur:L.append(cur)
    return L

WEIGHTS=[
 (400,FR,'Regular 400','NianMono-Regular.ttf','192',
  '笔画最轻、字腔最开敞，长段落与终端默认最耐看。macStyle 0、fsSelection 192，是家族唯一的 Regular 位；三款 cmap 完全一致。'),
 (500,FM,'Medium 500','NianMono-Medium.ttf','128',
  '比 Regular 重半级，字腔不挤；fsSelection 128，既非 Regular 也非 Bold 位。深底反白不发灰，UI 标签与次级标题最稳。'),
 (700,FB,'Bold 700','NianMono-Bold.ttf','160',
  '最重一档，macStyle 1、fsSelection 160。笔画端点平直不糊成块，标题与强调有力；长段落偏抢戏，宜短句与大字号。'),
]
SAMPLE=cov('NianMono -> => != 等宽')
PICK=cov('深浅底皆稳，反白不发灰、浅底不糊；代码与 UI 标签共用一档。Regular 偏轻、Bold 偏抢，Medium 最通用。')

def draw(d):
    y=PAD
    # ---------- 刊头：字号 1.333 等比 10 / 12 / 16 / 21.3 / 28.4 / 50.6 ----------
    at(d,PAD,y+10*0.82,'OFFICIAL TYPEFACE SPECIMEN  ·  浅 / 深对照  ·  三字重详解',F(FR,10),NOTE)
    y+=10*1.45+8
    hr(d,PAD,PAD+CW,y,INK,1.2); y+=10
    at(d,PAD,y+50.6*0.82,'NianMono / 3 Weights',F(FR,50.6),INK)
    y+=50.6*1.10
    at(d,PAD,y+16*0.82,'Regular 400  ·  Medium 500  ·  Bold 700',F(FR,16),ACC)
    y+=16*1.30
    at(d,PAD,y+10*0.82,'Version 1.000  ·  1000 upm  ·  半角 600 / 全角 1200  ·  30912 码位  ·  calt 21 组  ·  授权未随文件声明（fsType 0）  ·  %s'%DATE,F(FR,10),NOTE)
    y+=10*1.45+8
    hr(d,PAD,PAD+CW,y,INK,1.2); y+=10
    BODY=y
    # ---------- 双栏对称：左浅底深字 / 右深底浅字，各标名称 ----------
    XL=PAD; XR=MID+24; IW=MID-PAD-24      # 每栏内容宽 480
    def side(x,is_dark):
        ink,note,rule=(DINK,DNOTE,DRULE) if is_dark else (INK,NOTE,RULE)
        yy=BODY
        label='DARK / 深底浅字  ·  反白与小字号检验' if is_dark else 'LIGHT / 浅底深字  ·  小字号与灰度检验'
        at(d,x,yy+12*0.82,label,F(FR,12),ACC if is_dark else NOTE)
        yy+=12*1.45+4
        hr(d,x,x+IW,yy,rule,0.8); yy+=12
        for i,(w,path,nm,fn,fs,desc) in enumerate(WEIGHTS):
            # 标注行：10px，比 28.4px 样本低两级档位且不低于 10；纯 ASCII 保证单行
            meta='%02d / %s  ·  %s  ·  usWeightClass %d'%(i+1,nm,fn,w)
            at(d,x,yy+10*0.82,meta,F(FR,10),note)
            yy+=10*1.45+4
            # 真实轮廓样本，RAQM 启用 calt 连字；连字不改变步进，左右列位对齐
            ff=F(path,28.4,True)
            at(d,x,yy+28.4*0.84,SAMPLE,ff,ink)
            yy+=28.4*1.30
            # 特点说明：12px 正文，标注档位 10px
            pf=F(path,12)
            ls=wrap(cov(desc),pf,IW)
            assert len(ls)<=2,'%s 特点文字 %d 行，超过预留 2 行'%(nm,len(ls))
            for ln in ls:
                at(d,x,yy+12*0.84,ln,pf,ink)
                yy+=12*1.45
            yy+=13
        return yy
    yl=side(XL,False); yr=side(XR,True)
    assert max(yl,yr)<=602,'主体溢出: %.1f / %.1f'%(yl,yr)
    # 栏间细线（编辑风专属结构线）
    vr(d,MID,BODY,602,RULE,0.8)
    # ---------- 编辑推荐条（单行，不与页脚台账相压） ----------
    BY=602; BH=38
    rect(d,PAD,BY,PAD+CW,BY+BH,BAR)
    rect(d,PAD,BY,PAD+5,BY+BH,ACC)
    at(d,PAD+18,BY+24,"EDITOR'S PICK / 推荐",F(FR,10),ACC_D)
    at(d,PAD+170,BY+25,'Medium 500',F(FM,16),DINK)
    at(d,PAD+330,BY+24,PICK,F(FR,10),'#C9C4BA')
    # ---------- 页脚台账：10px 单行 ----------
    y=LH-PAD+2
    foot=('v1.000  ·  %d glyphs  ·  30912 codepoints  ·  3 weights  ·  1 feature (calt)  ·  '
          '授权未随文件声明（fsType 0）  ·  build nianmono-20261225-pick01')%GLYPHS
    ff=F(FR,10); xx=PAD
    for ch in foot:
        at(d,xx,y,ch,ff,NOTE if xx<MID else DNOTE)
        xx+=tw(ff,ch)
    assert xx<=PAD+CW,'页脚台账超出安全区'
    return y

def build():
    img=Image.new('RGB',(T(LW),T(LH)),PAPER)
    a=np.asarray(img).astype(np.int16)
    a=np.clip(a+np.random.default_rng(23).integers(-2,3,size=a.shape[:2])[...,None],0,255).astype(np.uint8)
    img=Image.fromarray(a,'RGB'); d=ImageDraw.Draw(img)
    # 深色区纯色覆盖右半（颗粒只留在浅色纸区，避免深色显脏）
    rect(d,MID,236,LW,LH,DARK)
    draw(d)
    return img

if __name__=='__main__':
    img=build()
    out=D+'NianMono-pick-16x10.png'
    img.save(out,'PNG',dpi=(144,144),icc_profile=ICC)
    print(out,img.size,'逻辑 %d×%d 16:10'%(LW,LH))
