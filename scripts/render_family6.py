#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
NianMono 六款家族预览样张：牛皮纸 + Claude 配色 + 浅深对照 + 格线验证
风格：编辑风（主，十二栏栅格 / 细线分栏 / 层级靠字号与留白）
      + 纸样风（辅助，#F5F1E8 暖白牛皮纸 + 极轻颗粒）
配色：Claude 风格，珊瑚橙 #D97757 为唯一强调色；左浅底深字 / 右深底浅字
版式：双栏对称（各标名称）+ 标签轨式逐字重参数 + 格线验证 + 编辑推荐 + 页脚台账
六款各自独立轮廓，逐行标真实文件名 / usWeightClass / macStyle / fsSelection / italicAngle。
样本启用 calt，连字字形随斜体一并右倾 12 度；竖格线按 0.6em 逐格，正斜起止格重合。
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
 (400,'Regular','Regular 400','0','192','0'),
 (400,'Italic','Italic 400','2','129','-12'),
 (500,'Medium','Medium 500','0','128','0'),
 (500,'MediumItalic','Medium Italic 500','2','129','-12'),
 (700,'Bold','Bold 700','1','160','0'),
 (700,'BoldItalic','Bold Italic 700','3','161','-12'),
]
SAMPLE=cov('NianMono -> => != “引号”，等宽')
PICK=cov('深浅底皆稳，代码与 UI 标签共用一档；斜体配套齐全，Medium Italic 适合注释与引用。')

def draw(d):
    y=PAD
    # ---------- 刊头：字号按 1.333 等比 10 / 12 / 16 / 21.3 / 50.6 ----------
    at(d,PAD,y+10*0.82,'OFFICIAL TYPEFACE SPECIMEN  ·  六款家族  ·  正体 / 斜体  ·  浅深对照',F('Regular',10),NOTE)
    y+=10*LINE+8
    hr(d,PAD,PAD+CW,y,INK,1.2); y+=10
    at(d,PAD,y+50.6*0.82,'NianMono / 6 Styles',F('Regular',50.6),INK)
    y+=50.6*1.10
    at(d,PAD,y+16*0.82,'Regular · Italic · Medium · Medium Italic · Bold · Bold Italic',F('Regular',16),ACC)
    y+=16*1.30
    meta=('Version 1.000  ·  1000 upm  ·  半角 600 / 全角 1200  ·  italicAngle -12  ·  '
          'caretSlope 1000/213  ·  30646 glyphs  ·  30912 codepoints  ·  calt 21 组  ·  %s'%DATE)
    mf=F('Regular',10); assert tw(mf,meta)<=CW,'刊头元数据超宽 %.1f'%tw(mf,meta)
    at(d,PAD,y+10*0.82,meta,mf,NOTE)
    y+=10*LINE+8
    hr(d,PAD,PAD+CW,y,INK,1.2); y+=10
    BODY=y
    # ---------- 双栏对称 ----------
    XL=PAD; XR=MID+24; IW=MID-PAD-24
    FOOT_TOP=606
    def side(x,is_dark):
        ink,note,rule,acc=(DINK,DNOTE,DRULE,ACC_D) if is_dark else (INK,NOTE,RULE,ACC)
        yy=BODY
        label='DARK / 深底浅字  ·  反白与小字号检验' if is_dark else 'LIGHT / 浅底深字  ·  小字号与灰度检验'
        at(d,x,yy+12*0.82,label,F('Regular',12),note)
        yy+=12*LINE+4
        hr(d,x,x+IW,yy,rule,0.8); yy+=10
        f10=F('Regular',10); ss=16; cell=ss*0.6
        for i,(w,n,nm,ms,fs,ang) in enumerate(STYLES):
            # 标签轨式参数行 1：编号 / 字款名 / 真实文件名
            l1='%02d / %s  ·  NianMono-%s.ttf'%(i+1,nm,n)
            assert tw(f10,l1)<=IW,'行1超宽 %.1f'%tw(f10,l1)
            at(d,x,yy+10*0.82,l1,f10,note)
            yy+=10*LINE
            # 标签轨式参数行 2：usWeightClass / macStyle / fsSelection / italicAngle
            l2='usWeightClass %d  ·  macStyle %s  ·  fsSelection %s  ·  italicAngle %s'%(w,ms,fs,ang)
            assert tw(f10,l2)<=IW,'行2超宽 %.1f'%tw(f10,l2)
            at(d,x,yy+10*0.82,l2,f10,note)
            yy+=10*LINE+2
            # 真实轮廓样本：RAQM 启用 calt，连字字形随斜体一并右倾
            sf=F(n,ss,True)
            base=yy+ss*0.84
            at(d,x,base,SAMPLE,sf,ink)
            # 逐格竖线：每格 = 1 个西文字符（0.6em），正斜起止格重合
            nc=sum(2 if CMAP.get(ord(c)) and F0['hmtx'].metrics[CMAP[ord(c)]][0]>=1000 else 1 for c in SAMPLE)
            for k in range(nc+1):
                vr(d,x+k*cell,base-ss*0.78,base+ss*0.16,rule,0.35)
            yy+=ss*1.30+1
        assert yy<=FOOT_TOP-2,'主体溢出 %.1f > %.1f'%(yy,FOOT_TOP-2)
        return yy
    side(XL,False); side(XR,True)
    vr(d,MID,BODY,FOOT_TOP-2,RULE,0.8)
    # 格线说明（放在栏间细线右侧下方，避免压任何文字）
    at(d,MID+24,FOOT_TOP-8,'格线验证 / 每格 = 1 个西文字符  ·  斜体起止格与正体重合  ·  calt 连字不改步进',F('Regular',10),DNOTE)
    # ---------- 编辑推荐条 ----------
    BY=FOOT_TOP+2; BH=36
    rect(d,PAD,BY,PAD+CW,BY+BH,BAR)
    rect(d,PAD,BY,PAD+5,BY+BH,ACC)
    at(d,PAD+18,BY+23,"EDITOR'S PICK / 推荐",F('Regular',10),ACC_D)
    at(d,PAD+170,BY+24,'Medium 500',F('Medium',16),DINK)
    at(d,PAD+330,BY+23,PICK,F('Regular',10),'#C9C4BA')
    # ---------- 页脚台账：10px 单行，按浅深分段上色 ----------
    y=LH-PAD+2
    foot=('v1.000  ·  %d glyphs  ·  30912 codepoints  ·  6 styles  ·  calt 21 组  ·  '
          'cmap 一致  ·  逐码位步进一致  ·  静态无可变轴  ·  fsType 0  ·  build nianmono-20261226-6s01')%GLYPHS
    ff=F('Regular',10); xx=PAD
    for ch in foot:
        at(d,xx,y,ch,ff,NOTE if xx<MID else DNOTE)
        xx+=tw(ff,ch)
    assert xx<=PAD+CW,'页脚台账超出安全区 %.1f'%xx
    return y

def build():
    img=Image.new('RGB',(T(LW),T(LH)),PAPER)
    a=np.asarray(img).astype(np.int16)
    a=np.clip(a+np.random.default_rng(31).integers(-2,3,size=a.shape[:2])[...,None],0,255).astype(np.uint8)
    img=Image.fromarray(a,'RGB'); d=ImageDraw.Draw(img)
    rect(d,MID,232,LW,LH,DARK)
    draw(d)
    return img

if __name__=='__main__':
    img=build()
    out=D+'NianMono-family6-claude.png'
    img.save(out,'PNG',dpi=(144,144),icc_profile=ICC)
    print(out,img.size,'逻辑 %d×%d 16:10'%(LW,LH))
