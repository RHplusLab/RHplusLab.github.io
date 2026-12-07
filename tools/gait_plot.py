# Walking Pattern 궤적 그래프 생성 (docs/images/walk/gait-trajectory.png)
# rhphumanoid_walking_module.cpp computeLegAngle()의 끝점 궤적(정상 상태, 전진)을 옮긴 것
# 기준: RHp_humanoid_controller main 446b706 — 보행 YAML 값이 바뀌면 아래 파라미터를 고쳐 다시 생성
# 사용: python tools/gait_plot.py docs/images/walk/gait-trajectory.png   (numpy, matplotlib 필요)
import sys, math, os
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
# 한글 글꼴: Windows 맑은 고딕, 없으면 Noto Sans CJK / NanumGothic 등 설치된 글꼴 사용
for f in ["C:/Windows/Fonts/malgun.ttf", "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", "/usr/share/fonts/truetype/nanum/NanumGothic.ttf"]:
    if os.path.exists(f):
        fm.fontManager.addfont(f); plt.rcParams["font.family"] = fm.FontProperties(fname=f).get_name(); break
plt.rcParams["axes.unicode_minus"]=False
P=0.600; dsp=0.3; ssp=1-dsp
X=0.020; FH=0.030; YS=0.02; ZS=0.005; FB=0.28
xmp=P*ssp; zmp=P*ssp/2; xsp=P/2; ysp=P; zsp=P/2
ls,le=(1-ssp)*P/4,(1+ssp)*P/4; rs,re=(3-ssp)*P/4,(3+ssp)*P/4
xm=X; xmsh=0; xs=X*FB; zm=FH/2; zmsh=zm/2; za=ZS; zash=ZS
def w(t,p,ps,m,ms): return m*math.sin(2*math.pi/p*t-ps)+ms
pi=math.pi
def ep(t):
    sx=w(t,xsp,pi,xs,0); sy=w(t,ysp,0,YS,0); sz=w(t,zsp,1.5*pi,za,zash)
    def lx(tt,ref,add=0): return w(tt,xmp,pi/2+2*pi/xmp*ref+add,xm,xmsh)
    def lz(tt,ref): return w(tt,zmp,pi/2+2*pi/zmp*ref,zm,zmsh)
    if t<=ls: Lx=lx(ls,ls); Lz=lz(ls,ls); Rz=lz(rs,rs)
    elif t<=le: Lx=lx(t,ls); Lz=lz(t,ls); Rz=lz(rs,rs)
    elif t<=rs: Lx=lx(le,ls); Lz=lz(le,ls); Rz=lz(rs,rs)
    elif t<=re: Lx=lx(t,rs,pi); Lz=lz(le,ls); Rz=lz(t,rs)
    else: Lx=lx(re,rs,pi); Lz=lz(le,ls); Rz=lz(re,rs)
    Rx=-Lx
    return sx,sy,sz,Lx,Rx,Lz,Rz
t=np.arange(0,P+1e-9,0.001); d=np.array([ep(x) for x in t])
z0=min(d[:,5].min(),d[:,6].min())
fig,ax=plt.subplots(3,1,figsize=(9,6.6),sharex=True)
for a in ax:
    for (s,e,c,l) in [(0,ls,"#eef1f8","DSP"),(ls,le,"#fdf1e3","왼발 스윙"),(le,rs,"#eef1f8","DSP"),(rs,re,"#e7f4ec","오른발 스윙"),(re,P,"#eef1f8","DSP")]:
        a.axvspan(s*1000,e*1000,color=c,lw=0)
    a.grid(alpha=.3)
for (s,e,l) in [(0,ls,"DSP"),(ls,le,"L-SSP"),(le,rs,"DSP"),(rs,re,"R-SSP"),(re,P,"DSP")]:
    ax[0].text((s+e)/2*1000,1.02,l,transform=ax[0].get_xaxis_transform(),ha="center",va="bottom",fontsize=9,color="#555")
T=t*1000
ax[0].plot(T,(d[:,5]-z0)*1000,c="#d9822b",lw=2,label="왼발"); ax[0].plot(T,(d[:,6]-z0)*1000,c="#2b8a57",lw=2,ls="--",label="오른발")
ax[0].set_ylabel("발 높이 z [mm]"); ax[0].legend(loc="upper right",fontsize=9)
ax[1].plot(T,d[:,3]*1000,c="#d9822b",lw=2,label="왼발"); ax[1].plot(T,d[:,4]*1000,c="#2b8a57",lw=2,ls="--",label="오른발")
ax[1].set_ylabel("발 전후 x [mm]\n(골반 기준)"); ax[1].legend(loc="upper right",fontsize=9)
ax[2].plot(T,d[:,1]*1000,c="#3f51b5",lw=2,label="swap y — 좌우 (swing_right_left)"); ax[2].plot(T,d[:,0]*1000,c="#888",lw=1.5,ls=":",label="swap x — 전후")
ax[2].set_ylabel("몸통 swap [mm]\n(양발에 공통 가산)"); ax[2].set_xlabel("한 주기 내 시간 [ms]  (period_time 600 ms, dsp_ratio 0.3)"); ax[2].legend(loc="upper right",fontsize=9)
ax[2].set_xlim(0,P*1000)
fig.tight_layout(); fig.savefig(sys.argv[1],dpi=110)
print(ls,le,rs,re)
