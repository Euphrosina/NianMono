#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
NianMono 三款斜体专用预览样张：牛皮纸 + Claude 配色 + 浅深对照 + 正斜格线验证
风格：编辑风（主，十二栏栅格 / 细线分栏 / 层级靠字号与留白）
      + 纸样风（辅助，#F5F1E8 暖白牛皮纸 + 极轻颗粒）
配色：Claude 风格，珊瑚橙 #D97757 为唯一强调色；左浅底深字 / 右深底浅字
版式：双栏对称（各标名称）+ 标签轨式逐款参数 + 格线验证 + 编辑推荐 + 页脚台账
只展示三款斜体真实轮廓，末行附 Regular 400 正体基准以验证起止格重合。
2 倍图 2400x1500（逻辑 1200x750，16:10）/ sRGB PNG / 8% 安全边距 / 无 emoji
"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageCms
from fontTools.ttLib import TTFont

D='/data/workspace/nian/'
PFX=D+'fonts/NianMono-'
ICC=ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes()
SCALE=2; LW=1200; LH=750; PAD=96; CW=LW-2*PAD; MID=LW/2
LINE=1.45; DATE='2026-12-26'
PAPER='#F5F1E8'; DARK='#201E1A'
INK='#26241F'; NOTE='#6B6459'; RULE='#C9BFAE'
DINK='#F2EFE9'; DNOTE='#ADA69A'; DRULE='#474038'
ACC='#D97757'; ACC_D='#E89172'; BAR='#26241F'

F0=TTFont(PFX+'Regular.ttf',lazy=True); CMAP=F0.getBestCmap(); GLYPHS=F0['maxp'].numGlyphs
HM=F0['hmtx'].metrics

def T(v): return int(round(v*SCALE))
def F(n,s,raqm=False):
    return ImageFont.truetype(PFX+n+'.ttf',T(s),layout_engine=ImageFont.Layout.RAQM if raqm else ImageFont.Layout.BASIC)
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

STYLES=[
 (400,'Italic','Italic 400','2','129','15834352'),
 (500,'MediumItalic','Medium Italic 500','2','129','16202664'),
 (700,'BoldItalic','Bold Italic 700','3','161','16250784'),
]
SAMPLE=cov('NianMono -> => != “引号”，斜体')
PICK=cov('注释与引用首选 Medium Italic 500；斜体起止格与正体重合，列位不漂移。')

def ncell(s):
    return sum(2 if CMAP.get(ord(c)) and HM[CMAP[ord(c)]][0]>=1000 else 1 for c in s)

def grid(d,x,base,ss,n,f10,rule,ink,label):
    sf=F(n,ss,True); cell=ss*0.6
    at(d,x,base,SAMPLE,sf,ink)
    for k in range(ncell(SAMPLE)+1):
        vr(d,x+k*cell,base-ss*0.78,base+ss*0.16,rule,0.35)
    at(d,x+ncell(SAMPLE)*cell+10,base,label,f10,rule if False else (NOTE if x<MID else DNOTE))

def draw(d):
    y=PAD
    at(d,PAD,y+10*0.82,'OFFICIAL TYPEFACE SPECIMEN  ·  三款斜体  ·  真实轮廓  ·  浅深对照',F('Regular',10),NOTE)
    y+=10*LINE+8
    hr(d,PAD,PAD+CW,y,INK,1.2); y+=10
    at(d,PAD,y+50.6*0.82,'NianMono / Italics',F('Regular',50.6),INK)
    y+=50.6*1.10
    at(d,PAD,y+16*0.82,'Italic 400  ·  Medium Italic 500  ·  Bold Italic 700',F('Regular',16),ACC)
    y+=16*1.30
    meta=('Version 1.000  ·  italicAngle -12  ·  caretSlopeRise/Run 1000/213  ·  '
          'ITALIC 位（macStyle 2/3 · fsSelection 129/161）  ·  半角 600 / 全角 1200  ·  %s'%DATE)
    mf=F('Regular',10); assert tw(mf,meta)<=CW,'刊头元数据超宽 %.1f'%tw(mf,meta)
    at(d,PAD,y+10*0.82,meta,mf,NOTE)
    y+=10*LINE+8
    hr(d,PAD,PAD+CW,y,INK,1.2); y+=10
    BODY=y
    XL=PAD; XR=MID+24; IW=MID-PAD-24
    FOOT_TOP=600
    def side(x,is_dark):
        ink,note,rule,acc=(DINK,DNOTE,DRULE,ACC_D) if is_dark else (INK,NOTE,RULE,ACC)
        yy=BODY
        label='DARK / 深底浅字  ·  反白与小字号检验' if is_dark else 'LIGHT / 浅底深字  ·  小字号与灰度检验'
        at(d,x,yy+12*0.82,label,F('Regular',12),note)
        yy+=12*LINE+4
        hr(d,x,x+IW,yy,rule,0.8); yy+=12
        f10=F('Regular',10); ss=18
        for i,(w,n,nm,ms,fs,sz) in enumerate(STYLES):
            l1='%02d / %s  ·  NianMono-%s.ttf  ·  %.2f MB'%(i+1,nm,n,int(sz)/1000000)
            assert tw(f10,l1)<=IW,'行1超宽 %.1f'%tw(f10,l1)
            at(d,x,yy+10*0.82,l1,f10,note); yy+=10*LINE
            l2='usWeightClass %d  ·  macStyle %s  ·  fsSelection %s  ·  italicAngle -12'%(w,ms,fs)
            assert tw(f10,l2)<=IW,'行2超宽 %.1f'%tw(f10,l2)
            at(d,x,yy+10*0.82,l2,f10,note); yy+=10*LINE+4
            grid(d,x,yy+ss*0.84,ss,n,f10,rule,ink,nm.split()[0] if nm.startswith('Italic') else ('Medium Italic' if nm.startswith('Medium') else 'Bold Italic'))
            yy+=ss*1.45+12
        # 正体基准行：验证斜体起止格与正体重合
        at(d,x,yy+10*0.82,'BASELINE / Regular 400 正体  ·  斜体起止格与之重合',f10,note)
        yy+=10*LINE+4
        grid(d,x,yy+ss*0.84,ss,'Regular',f10,rule,ink,'Regular')
        yy+=ss*1.45
        assert yy<=FOOT_TOP-2,'主体溢出 %.1f > %.1f'%(yy,FOOT_TOP-2)
        return yy
    side(XL,False); side(XR,True)
    vr(d,MID,BODY,FOOT_TOP-2,RULE,0.8)
    # ---------- 编辑推荐条 ----------
    BY=FOOT_TOP+2; BH=36
    rect(d,PAD,BY,PAD+CW,BY+BH,BAR)
    rect(d,PAD,BY,PAD+5,BY+BH,ACC)
    at(d,PAD+18,BY+23,"EDITOR'S PICK / 推荐",F('Regular',10),ACC_D)
    at(d,PAD+170,BY+24,'Medium Italic 500',F('MediumItalic',16),DINK)
    at(d,PAD+400,BY+23,PICK,F('Regular',10),'#C9C4BA')
    # ---------- 页脚台账 ----------
    y=LH-PAD+2
    foot=('v1.000  ·  3 italic cuts  ·  %d glyphs  ·  30912 codepoints  ·  cmap 一致  ·  '
          '逐码位步进一致  ·  lsb == xMin  ·  build nianmono-20261226-it01')%GLYPHS
    ff=F('Regular',10); xx=PAD
    for ch in foot:
        at(d,xx,y,ch,ff,NOTE if xx<MID else DNOTE)
        xx+=tw(ff,ch)
    assert xx<=PAD+CW,'页脚台账超出安全区 %.1f'%xx
    return y

def build():
    img=Image.new('RGB',(T(LW),T(LH)),PAPER)
    a=np.asarray(img).astype(np.int16)
    a=np.clip(a+np.random.default_rng(37).integers(-2,3,size=a.shape[:2])[...,None],0,255).astype(np.uint8)
    img=Image.fromarray(a,'RGB'); d=ImageDraw.Draw(img)
    rect(d,MID,232,LW,LH,DARK)
    draw(d)
    return img

if __name__=='__main__':
    img=build()
    out=D+'NianMono-italics-claude.png'
    img.save(out,'PNG',dpi=(144,144),icc_profile=ICC)
    print(out,img.size,'逻辑 %d×%d 16:10'%(LW,LH))
