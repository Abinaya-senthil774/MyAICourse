"""Analytical vs numerical Jacobians of a planar 2-link arm (L1=L2=1 m)."""
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"figure.dpi":150,"font.size":9,"savefig.bbox":"tight"})
L1=L2=1.0; EPS=np.finfo(float).eps
d2r=np.deg2rad

# ---------- model ----------
def fk(q):
    q1,q2=q
    return np.array([L1*np.cos(q1)+L2*np.cos(q1+q2), L1*np.sin(q1)+L2*np.sin(q1+q2)])
def J_an(q):
    q1,q2=q; s1,c1,s12,c12=np.sin(q1),np.cos(q1),np.sin(q1+q2),np.cos(q1+q2)
    return np.array([[-L1*s1-L2*s12, -L2*s12],[ L1*c1+L2*c12,  L2*c12]])
def J_central(q,h):
    J=np.zeros((2,2))
    for j in range(2):
        e=np.zeros(2); e[j]=h
        J[:,j]=(fk(q+e)-fk(q-e))/(2*h)
    return J
def J_forward(q,h):
    J=np.zeros((2,2)); f0=fk(q)
    for j in range(2):
        e=np.zeros(2); e[j]=h
        J[:,j]=(fk(q+e)-f0)/h
    return J
fro=lambda A: np.linalg.norm(A,"fro")
def errs(q,h,fn):
    Ja=J_an(q); Jn=fn(q,h); E=fro(Ja-Jn); return E,E/fro(Ja)

# ---------- Hessian (tensor H[i,j,k]=d2 p_i / dq_j dq_k) ----------
def H_an(q):
    q1,q2=q; c1,s1,c12,s12=np.cos(q1),np.sin(q1),np.cos(q1+q2),np.sin(q1+q2)
    H=np.zeros((2,2,2))
    H[0,0,0]=-L1*c1-L2*c12; H[0,0,1]=H[0,1,0]=H[0,1,1]=-L2*c12
    H[1,0,0]=-L1*s1-L2*s12; H[1,0,1]=H[1,1,0]=H[1,1,1]=-L2*s12
    return H
def H_second_diff(q,h):          # 2nd-order differences of FK itself (error ~ eps/h^2)
    H=np.zeros((2,2,2)); f0=fk(q); E=np.eye(2)*h
    for j in range(2):
        for k in range(2):
            if j==k: H[:,j,k]=(fk(q+E[j])-2*f0+fk(q-E[j]))/h**2
            else:    H[:,j,k]=(fk(q+E[j]+E[k])-fk(q+E[j]-E[k])-fk(q-E[j]+E[k])+fk(q-E[j]-E[k]))/(4*h**2)
    return H
def H_from_J(q,h):               # central difference of the ANALYTICAL Jacobian (error ~ eps/h)
    H=np.zeros((2,2,2))
    for k in range(2):
        e=np.zeros(2); e[k]=h
        dJ=(J_an(q+e)-J_an(q-e))/(2*h)      # dJ[i,j]=d J_ij / d q_k = d2 p_i/dq_j dq_k
        H[:,:,k]=dJ
    return H

configs={"(0,30)":(0,30),"(0,90)":(0,90),"(45,45)":(45,45),"(30,0)":(30,0)}
Q={k:np.array([d2r(a),d2r(b)]) for k,(a,b) in configs.items()}
H7=[1e-1,1e-2,1e-3,1e-4,1e-5,1e-6,1e-7]
Hx=np.logspace(-1,-12,45)             # extended grid for the optimum / forward-vs-central plot

# ---------- 1. table for the 7 required step sizes ----------
rows=[]
for name,q in Q.items():
    Ja=J_an(q)
    for h in H7:
        Ec,Rc=errs(q,h,J_central); Ef,Rf=errs(q,h,J_forward)
        rows.append(dict(config=name,h=h,E_central=Ec,Rel_central=Rc,E_forward=Ef,Rel_forward=Rf,
                         normJ=fro(Ja),detJ=np.linalg.det(Ja),cond=np.linalg.cond(Ja),r=np.linalg.norm(fk(q))))
T=pd.DataFrame(rows); T.to_csv("table_required_steps.csv",index=False)
pd.set_option("display.width",220)
print(T.pivot(index="h",columns="config",values="E_central").map(lambda v:f"{v:.2e}").iloc[::-1])
print(T.pivot(index="h",columns="config",values="Rel_central").map(lambda v:f"{v:.2e}").iloc[::-1])
print(T.groupby("config")[["normJ","detJ","cond","r"]].first())

# ---------- 2. optimal h per config (extended grid) ----------
best=[]
for name,q in Q.items():
    E=np.array([errs(q,h,J_central)[0] for h in Hx]); i=E.argmin()
    Ef=np.array([errs(q,h,J_forward)[0] for h in Hx]); j=Ef.argmin()
    best.append(dict(config=name,h_opt_central=Hx[i],E_min_central=E[i],h_opt_forward=Hx[j],E_min_forward=Ef[j]))
B=pd.DataFrame(best); B.to_csv("best_h.csv",index=False); print(B)

# ---------- 3. exact truncation law check:  J_num = (sin h / h) J_an  (no roundoff) ----------
for name,q in Q.items():
    h=1e-2; Jn=J_central(q,h); print(name,"ratio",np.round((Jn/J_an(q))[np.abs(J_an(q))>1e-9],8),"sin(h)/h=",np.sin(h)/h)

# ---------- 4. whole configuration range: grid 0..360 x -180..180 deg (q2 grid avoids nothing: singularities included) ----------
g1=np.deg2rad(np.arange(0,360,10)); g2=np.deg2rad(np.arange(-180,181,10))
Hs=np.logspace(-1,-12,45)
AE=np.zeros((len(Hs),len(g1)*len(g2))); RE=AE.copy(); AEf=AE.copy()
cfg=[(a,b) for a in g1 for b in g2]
for ih,h in enumerate(Hs):
    for ic,(a,b) in enumerate(cfg):
        q=np.array([a,b]); AE[ih,ic],RE[ih,ic]=errs(q,h,J_central); AEf[ih,ic]=errs(q,h,J_forward)[0]
np.save("AE.npy",AE)
opt_h=Hs[AE.argmin(0)]
print("per-config optimal h (central): median %.1e  p5 %.1e  p95 %.1e"%(np.median(opt_h),*np.percentile(opt_h,[5,95])))
worst=AE.max(1); med=np.median(AE,1); mn=AE.min(1)
print("h, worst, median:"); 
for h,w,m in zip(Hs,worst,med): print(f"{h:.1e} {w:.2e} {m:.2e}")
imin=worst.argmin(); print("minimax h (central):",Hs[imin],worst[imin])
for tol in (1e-8,1e-9,1e-10):
    ok=Hs[worst<tol]; print("worst-case error <",tol,"for h in [%.1e, %.1e]"%(ok.min(),ok.max()) if len(ok) else "none")
# forward minimax
wf=AEf.max(1); print("minimax h (forward):",Hs[wf.argmin()],wf.min())

# ---------- 5. sensitivity vs configuration at three step sizes ----------
def field(h,rel=False):
    Z=np.zeros((len(g2),len(g1)))
    for i,a in enumerate(g1):
        for j,b in enumerate(g2):
            q=np.array([a,b]); E,R=errs(q,h,J_central); Z[j,i]=R if rel else E
    return Z
# q1 invariance check: J_an rotates with q1 -> error should not depend on q1 up to roundoff. Show vs q2.
q2s=np.deg2rad(np.linspace(-180,180,181))
fig,ax=plt.subplots(1,3,figsize=(11,3.2))
for a,h,t in zip(ax,[1e-2,1e-5,1e-8],["Truncation-dominated (h=1e-2)","Near optimum (h=1e-5)","Round-off-dominated (h=1e-8)"]):
    Z=np.array([[errs(np.array([a1,b]),h,J_central)[0] for b in q2s] for a1 in np.deg2rad([0,45,90,135])])
    for k,a1 in enumerate([0,45,90,135]): a.plot(np.rad2deg(q2s),Z[k],lw=1,label=f"q1={a1}°")
    a.set_yscale("log"); a.set_xlabel("q2 (deg)"); a.set_title(t); a.grid(alpha=.3,which="both")
ax[0].set_ylabel("E_J (Frobenius)"); ax[0].legend(fontsize=7)
plt.savefig("figs/error_vs_q2.png"); plt.close()

# ---------- 6. Hessian ----------
Hrows=[]
for name,q in Q.items():
    Ha=H_an(q)
    for h in Hx:
        Hrows.append(dict(config=name,h=h,E_second=np.linalg.norm(Ha-H_second_diff(q,h)),E_fromJ=np.linalg.norm(Ha-H_from_J(q,h))))
HT=pd.DataFrame(Hrows); HT.to_csv("hessian_errors.csv",index=False)
print(HT.groupby("config").apply(lambda d: pd.Series({"h_opt_second":d.h[d.E_second.idxmin()],"Emin_second":d.E_second.min(),
        "h_opt_fromJ":d.h[d.E_fromJ.idxmin()],"Emin_fromJ":d.E_fromJ.min()})))

# ---------- PLOTS ----------
cols=dict(zip(Q,["C0","C1","C2","C3"])); mk=dict(zip(Q,["o","s","^","d"]))
# (a) required: abs & rel error vs h, central
fig,ax=plt.subplots(1,2,figsize=(9,3.4))
for name in Q:
    d=T[T.config==name]
    ax[0].loglog(d.h,d.E_central,mk[name]+"-",c=cols[name],label=name)
    ax[1].loglog(d.h,d.Rel_central,mk[name]+"-",c=cols[name],label=name)
hh=np.array(H7); ax[0].loglog(hh,hh**2/6*2.5,"k:",lw=.8,label=r"$\propto h^2$"); ax[0].loglog(hh,1e-16*2/hh,"k--",lw=.8,label=r"$\propto \epsilon/h$")
ax[0].set_ylabel(r"$E_J=\|J_a-J_n\|_F$"); ax[1].set_ylabel(r"$E_{rel}$")
for a in ax: a.set_xlabel("step size h"); a.grid(alpha=.3,which="both"); a.invert_xaxis()
ax[0].legend(fontsize=7,title="(q1,q2) deg"); plt.savefig("figs/error_vs_h_required.png"); plt.close()

# (b) central vs forward, extended range, all configs
fig,ax=plt.subplots(figsize=(4.6,3.4))
for name in Q:
    Ec=[errs(Q[name],h,J_central)[0] for h in Hx]; Ef=[errs(Q[name],h,J_forward)[0] for h in Hx]
    ax.loglog(Hx,Ec,"-",c=cols[name],lw=1,label=f"central {name}"); ax.loglog(Hx,Ef,"--",c=cols[name],lw=1)
ax.loglog(Hx,Hx/2*2,"k:",lw=.7); ax.loglog(Hx,Hx**2/6*2,"k:",lw=.7)
ax.text(1e-3,3e-4,"slope 1 (forward)",fontsize=6); ax.text(2e-2,1e-5,"slope 2 (central)",fontsize=6)
ax.set_xlabel("step size h"); ax.set_ylabel(r"$E_J$"); ax.grid(alpha=.3,which="both"); ax.invert_xaxis(); ax.legend(fontsize=5.5)
ax.set_title("solid: central, dashed: forward",fontsize=8); plt.savefig("figs/central_vs_forward.png"); plt.close()

# (c) whole configuration range: band over 2701 configs
fig,ax=plt.subplots(1,2,figsize=(9,3.4))
ax[0].fill_between(Hs,np.percentile(AE,5,axis=1),np.percentile(AE,95,axis=1),alpha=.3,label="5–95 percentile")
ax[0].loglog(Hs,med,"k-",label="median"); ax[0].loglog(Hs,worst,"r-",label="worst case (max)")
ax[0].axvspan(2e-6,5e-5,color="g",alpha=.12); ax[0].set_xlabel("h"); ax[0].set_ylabel(r"$E_J$"); ax[0].invert_xaxis(); ax[0].legend(fontsize=7)
ax[0].grid(alpha=.3,which="both"); ax[0].set_title(f"{AE.shape[1]} configurations (green = recommended)")
ax[1].hist(np.log10(opt_h),bins=np.arange(-9,-3.5,.25),color="C4"); ax[1].set_xlabel(r"$\log_{10}$ of best h per configuration"); ax[1].set_ylabel("count")
ax[1].set_title("Optimal h is configuration-dependent"); plt.savefig("figs/config_range.png"); plt.close()

# (d) heat maps of E_J over (q1,q2) at h=1e-3 and 1e-7  + |p| and sigma_min context
fig,ax=plt.subplots(1,3,figsize=(11,3.2))
for a,h in zip(ax[:2],[1e-3,1e-7]):
    Z=field(h); im=a.imshow(Z,origin="lower",extent=[0,360,-180,180],aspect="auto",cmap="viridis",norm=matplotlib.colors.LogNorm()); a.set_title(f"E_J at h={h:g}"); plt.colorbar(im,ax=a,shrink=.8)
    a.set_xlabel("q1 (deg)"); a.set_ylabel("q2 (deg)")
reach=np.array([[np.linalg.norm(fk(np.array([a,b]))) for a in g1] for b in g2])
im=ax[2].imshow(reach,origin="lower",extent=[0,360,-180,180],aspect="auto"); ax[2].set_title("|p| (end-effector distance)"); plt.colorbar(im,ax=ax[2],shrink=.8); ax[2].set_xlabel("q1 (deg)")
plt.savefig("figs/heatmaps.png"); plt.close()

# (e) Hessian
fig,ax=plt.subplots(figsize=(4.6,3.4))
for name in Q:
    d=HT[HT.config==name]; ax.loglog(d.h,d.E_second,"-",c=cols[name],lw=1,label=f"2nd diff of FK {name}"); ax.loglog(d.h,d.E_fromJ,"--",c=cols[name],lw=1)
ax.set_xlabel("h"); ax.set_ylabel(r"$\|H_a-H_n\|_F$"); ax.invert_xaxis(); ax.grid(alpha=.3,which="both"); ax.legend(fontsize=5.5)
ax.set_title("solid: FK second difference, dashed: diff of analytical J",fontsize=7); plt.savefig("figs/hessian.png"); plt.close()
