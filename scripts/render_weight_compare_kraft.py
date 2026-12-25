#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
NianMono 字重对比图：牛皮纸 + Claude 配色 + 参数全景
风格：编辑风（主，十二栏栅格 / 细线分栏 / 层级靠字号与留白）
      + 纸样风（辅助，#F5F1E8 暖白牛皮纸 + 极轻颗粒）
配色：Claude 风格，珊瑚橙 #D97757 为唯一强调色；左侧浅底深字、右侧深底浅字
版式：双栏对称（浅深对照，各标名称）+ 标签轨式逐字重参数 + 格线验证 + 页脚台账
参数展示对齐"字重对比卡"的密度：逐字重标 usWeightClass / PostScript / macStyle /
fsSelection / 文件名，附代码样本、中文灰度递进与每格 = 1 西文字符的格线验证。
2 倍图 2400x1500（逻辑 1200x750，16:10）/ sRGB PNG / 8% 安全边距 / 无 emoji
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
SCALE=2; LW=1200; LH=750; PAD=96; CW=LW-2*PAD; MID=LW/2
LINE=1.45; DATE='2026-12-25'

PAPER='#F5F1E8'; DARK='#201E1A'
INK='#26241F'; NOTE='#6B6459'; RULE='#C9BFAE'
DINK='#F2EFE9'; DNOTE='#ADA69A'; DRULE='#474038'
ACC='#D97757'; ACC_D='#E89172'; BAR='#26241F'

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

WEIGHTS=[
 (400,FR,'Regular 400','NianMono-Regular.ttf','NianMono-Regular','0','192'),
 (500,FM,'Medium 500','NianMono-Medium.ttf','NianMono-Medium','0','128'),
 (700,FB,'Bold 700','NianMono-Bold.ttf','NianMono-Bold','1','160'),
]
CODE=cov('const 提示 = "中等字重 500W 挺合适";')
ZH=cov('猫笔千锤岁月长，哨文万遍见真功。')
GRID=cov('汉字，中文 "引号" => ABC')
PICK=cov('深浅底皆稳，代码与 UI 标签共用一档；Regular 偏轻、Bold 偏抢，Medium 最通用。')

def draw(d):
    y=PAD
    # ---------- 刊头：字号按 1.333 等比 10 / 12 / 16 / 21.3 / 50.6 ----------
    at(d,PAD,y+10*0.82,'OFFICIAL TYPEFACE SPECIMEN  ·  浅 / 深对照  ·  三字重参数全景',F(FR,10),NOTE)
    y+=10*LINE+8
    hr(d,PAD,PAD+CW,y,INK,1.2); y+=10
    at(d,PAD,y+50.6*0.82,'NianMono / 3 Weights',F(FR,50.6),INK)
    y+=50.6*1.10
    at(d,PAD,y+16*0.82,'Regular 400  ·  Medium 500  ·  Bold 700',F(FR,16),ACC)
    y+=16*1.30
    meta=('Version 1.000  ·  1000 upm  ·  半角 600 / 全角 1200  ·  usWidthClass 5  ·  '
          'hhea 940/-260/0  ·  30646 glyphs  ·  30912 codepoints  ·  fsType 0  ·  %s'%DATE)
    mf=F(FR,10); assert tw(mf,meta)<=CW,'刊头元数据超宽'
    at(d,PAD,y+10*0.82,meta,mf,NOTE)
    y+=10*LINE+8
    hr(d,PAD,PAD+CW,y,INK,1.2); y+=10
    BODY=y
    # ---------- 双栏对称：左浅底深字 / 右深底浅字，各标名称 ----------
    XL=PAD; XR=MID+24; IW=MID-PAD-24
    FOOT_TOP=604
    def side(x,is_dark):
        ink,note,rule,acc=(DINK,DNOTE,DRULE,ACC_D) if is_dark else (INK,NOTE,RULE,ACC)
        yy=BODY
        label='DARK / 深底浅字  ·  反白与小字号检验' if is_dark else 'LIGHT / 浅底深字  ·  小字号与灰度检验'
        at(d,x,yy+12*0.82,label,F(FR,12),note)
        yy+=12*LINE+4
        hr(d,x,x+IW,yy,rule,0.8); yy+=12
        for i,(w,path,nm,fn,ps,ms,fs) in enumerate(WEIGHTS):
            # 标签轨式参数行 1：字重名 / 文件名 / usWeightClass（10px 标注档位）
            l1='%02d / %s  ·  %s  ·  usWeightClass %d'%(i+1,nm,fn,w)
            f10=F(FR,10); assert tw(f10,l1)<=IW,'参数行1超宽 %.1f'%tw(f10,l1)
            at(d,x,yy+10*0.82,l1,f10,note)
            yy+=10*LINE+4
            # 代码样本：单强调色标关键字，其余正文；真实轮廓，无伪粗
            cf=F(path,16)
            kw='const'; rest=CODE[len(kw):]
            at(d,x,yy+16*0.84,kw,cf,acc)
            at(d,x+tw(cf,kw),yy+16*0.84,rest,cf,ink)
            yy+=16*LINE
            # 中文灰度递进句
            zf=F(path,14)
            at(d,x,yy+14*0.84,ZH,zf,ink)
            yy+=14*LINE
            # 标签轨式参数行 2：PostScript / macStyle / fsSelection / 轮廓独立性
            l2='PostScript %s  ·  macStyle %s  ·  fsSelection %s  ·  独立轮廓'%(ps,ms,fs)
            assert tw(f10,l2)<=IW,'参数行2超宽 %.1f'%tw(f10,l2)
            at(d,x,yy+10*0.82,l2,f10,note)
            yy+=10*LINE+8
        # 格线验证：三字重同一位置起止，每格 = 1 个西文字符（0.6em）
        at(d,x,yy+10*0.82,'格线验证  /  每格 = 1 个西文字符  ·  calt 连字不改步进',f10,note)
        yy+=10*LINE+4
        gs=12; cell=gs*0.6
        hm=ft['hmtx'].metrics
        def units(ch):
            gn=CMAP.get(ord(ch))
            if gn is None: return 1
            aw=hm[gn][0] if gn in hm else 600
            return 2 if aw>=1000 else 1
        ncell=sum(units(ch) for ch in GRID)
        gf_cache={w:F(path,gs,True) for w,path,nm,fn,ps,ms,fs in WEIGHTS}
        gy0=yy
        for w,path,nm,fn,ps,ms,fs in WEIGHTS:
            gf=gf_cache[w]
            at(d,x,yy+gs*0.84,GRID,gf,ink)
            tag=nm.split()[0]
            at(d,x+ncell*cell+10,yy+gs*0.84,tag,f10,note)
            yy+=gs*LINE
        # 竖格线只覆盖文本实际占用的格数，验证三字重同一位置起止
        for k in range(ncell+1):
            vr(d,x+k*cell,gy0+gs*0.2,yy-gs*LINE*0.1,rule,0.4)
        assert yy<=FOOT_TOP-2,'主体溢出 %.1f > %.1f'%(yy,FOOT_TOP-2)
        return yy
    side(XL,False); side(XR,True)
    vr(d,MID,BODY,FOOT_TOP-2,RULE,0.8)
    # ---------- 编辑推荐条（单行） ----------
    BY=FOOT_TOP+2; BH=38
    rect(d,PAD,BY,PAD+CW,BY+BH,BAR)
    rect(d,PAD,BY,PAD+5,BY+BH,ACC)
    at(d,PAD+18,BY+24,"EDITOR'S PICK / 推荐",F(FR,10),ACC_D)
    at(d,PAD+170,BY+25,'Medium 500',F(FM,16),DINK)
    at(d,PAD+330,BY+24,PICK,F(FR,10),'#C9C4BA')
    # ---------- 页脚台账：10px 单行，按浅深分段上色 ----------
    y=LH-PAD+2
    foot=('v1.000  ·  %d glyphs  ·  30912 codepoints  ·  3 weights  ·  calt 21 组  ·  '
          'cmap 3 子表一致  ·  静态无可变轴  ·  fsType 0  ·  '
          'build nianmono-20261225-wc02')%GLYPHS
    ff=F(FR,10); xx=PAD
    for ch in foot:
        at(d,xx,y,ch,ff,NOTE if xx<MID else DNOTE)
        xx+=tw(ff,ch)
    assert xx<=PAD+CW,'页脚台账超出安全区 %.1f'%xx
    return y

def build():
    img=Image.new('RGB',(T(LW),T(LH)),PAPER)
    a=np.asarray(img).astype(np.int16)
    a=np.clip(a+np.random.default_rng(27).integers(-2,3,size=a.shape[:2])[...,None],0,255).astype(np.uint8)
    img=Image.fromarray(a,'RGB'); d=ImageDraw.Draw(img)
    rect(d,MID,232,LW,LH,DARK)   # 深色区纯色，纸纹只留在浅色区
    draw(d)
    return img

if __name__=='__main__':
    img=build()
    out=D+'NianMono-weight-compare-kraft.png'
    img.save(out,'PNG',dpi=(144,144),icc_profile=ICC)
    print(out,img.size,'逻辑 %d×%d 16:10'%(LW,LH))
