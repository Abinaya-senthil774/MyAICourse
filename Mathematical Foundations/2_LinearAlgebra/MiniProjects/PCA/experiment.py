"""PCA for robot sensor data: variance preserved vs prediction preserved vs compute saved."""
import time, json, warnings
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, seaborn as sns
from scipy import stats
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_recall_fscore_support, recall_score
import pickle, sys, os
SCEN = sys.argv[1] if len(sys.argv)>1 else "A"   # A: subtle encoder fault included; B: no encoder fault
warnings.filterwarnings("ignore")
plt.rcParams.update({"figure.dpi": 150, "font.size": 9, "savefig.bbox": "tight"})
FIG = f"figs/{SCEN}_"
OUT = f"out_{SCEN}/"; os.makedirs(OUT, exist_ok=True)

# ------------------------------------------------------------------ 1. DATA
def make_data(n=6000, seed=0):
    """Synthetic differential-drive robot. Latent drivers: speed, turning, load, terrain, thermal state.
    Classes: 0 normal, 1 bearing wear, 2 motor overheating, 3 encoder fault."""
    r = np.random.default_rng(seed)
    y = r.choice(4, n, p=[.4, .2, .2, .2]) if SCEN=="A" else r.choice(3, n, p=[.5, .25, .25])
    v    = r.normal(0, 1, n) * 1.0            # forward speed (m/s)
    w    = r.normal(0, 1, n) * 0.5            # turning rate
    load = r.normal(0, 1, n)                  # payload / slope
    terr = np.abs(r.normal(0, 1, n))          # terrain roughness
    heat = r.normal(0, 1, n)                  # ambient/thermal state
    wl, wr = v - w, v + w                     # wheel speeds (rad/s scaled)
    e = lambda s: r.normal(0, s, n)
    X = {}
    X["wheel_speed_L"] = 20*wl + e(1.0)
    X["wheel_speed_R"] = 20*wr + e(1.0)
    X["encoder_vel_L"] = 20*wl + e(1.0)
    X["encoder_vel_R"] = 20*wr + e(1.0)
    X["imu_acc_x"]     = 0.8*v + 0.3*terr + e(.15)
    X["imu_acc_y"]     = 0.5*w*v + e(.15)
    X["imu_acc_z"]     = 9.81 + 0.5*terr + e(.1)
    X["imu_gyro_x"]    = 0.2*terr + e(.1)
    X["imu_gyro_y"]    = 0.2*terr + 0.1*v + e(.1)
    X["imu_gyro_z"]    = 1.5*w + e(.1)
    X["motor_current_L"] = 800 + 300*np.abs(wl) + 250*load + e(60)     # mA
    X["motor_current_R"] = 800 + 300*np.abs(wr) + 250*load + e(60)
    X["motor_temp"]    = 45 + 6*heat + 2*load + e(1.5)                 # deg C
    X["vib_rms"]       = 0.5 + 0.3*terr + 0.05*np.abs(v) + e(.05)
    X["vib_peak"]      = 1.5 + 0.9*terr + 0.1*np.abs(v) + e(.15)
    X["vib_kurtosis"]  = 3.0 + 0.2*terr + e(.3)
    X = pd.DataFrame(X)
    # ---- faults ----
    m = y == 1   # bearing wear: impulsive vibration -> kurtosis up, rms nearly unchanged
    X.loc[m, "vib_kurtosis"] += 1.2
    X.loc[m, "vib_rms"] += 0.03
    m = y == 2   # overheating: temp and both currents up
    X.loc[m, "motor_temp"] += 7
    X.loc[m, ["motor_current_L", "motor_current_R"]] += 120
    m = y == 3   # encoder fault: encoder-L drifts away from wheel-L (tiny vs. +-20*speed range)
    X.loc[m, "encoder_vel_L"] -= 5.0
    return X, y

# ------------------------------------------------------------------ 2. MODELS
def get_model(name, seed):
    if name == "LogReg":
        return LogisticRegression(max_iter=2000, random_state=seed)
    return RandomForestClassifier(n_estimators=100, random_state=seed, n_jobs=1)

def fit_pipeline(Xtr, ytr, Xte, yte, k, model_name, seed, standardise=True):
    """k=None -> baseline (all features). PCA fitted on TRAIN only (no leakage)."""
    sc = StandardScaler(with_std=standardise).fit(Xtr)
    Ztr, Zte = sc.transform(Xtr), sc.transform(Xte)
    t0 = time.perf_counter()
    if k is not None:
        pca = PCA(n_components=k, random_state=seed).fit(Ztr)
        Ptr, Pte = pca.transform(Ztr), pca.transform(Zte)
        recon = np.mean((Zte - pca.inverse_transform(Pte))**2)
        evr = pca.explained_variance_ratio_.sum()
    else:
        Ptr, Pte, recon, evr = Ztr, Zte, 0.0, 1.0
    mdl = get_model(model_name, seed).fit(Ptr, ytr)
    train_t = time.perf_counter() - t0
    t0 = time.perf_counter()
    for _ in range(3): pred = mdl.predict(Pte)
    inf_t = (time.perf_counter() - t0) / 3
    p, r, f, _ = precision_recall_fscore_support(yte, pred, average="macro", zero_division=0)
    size = len(pickle.dumps(mdl)) / 1024
    return dict(n_feat=Ptr.shape[1], evr=evr, recon=recon, acc=accuracy_score(yte, pred),
                prec=p, rec=r, f1=f, train_s=train_t, inf_us=inf_t*1e6/len(yte),  # us / sample
                size_kb=size, per_class_recall=recall_score(yte, pred, average=None))

# ------------------------------------------------------------------ 3. MAIN
X, y = make_data()
names = list(X.columns); d = len(names); NC = len(np.unique(y))
print("shape", X.shape, "class balance", np.bincount(y) / len(y))

# explained-variance thresholds are determined on the training data (seed 0 split, and re-done per seed)
def k_for(Ztr, thr):
    ev = PCA().fit(Ztr).explained_variance_ratio_
    return int(np.searchsorted(np.cumsum(ev), thr) + 1)

SEEDS = list(range(10))
rows = []
for seed in SEEDS:
    Xtr, Xte, ytr, yte = train_test_split(X.values, y, test_size=.3, stratify=y, random_state=seed)
    Ztr = StandardScaler().fit_transform(Xtr)
    ks = {"PCA-90": k_for(Ztr, .90), "PCA-95": k_for(Ztr, .95), "PCA-99": k_for(Ztr, .99)}
    for mn in ["LogReg", "RandomForest"]:
        for exp, k in [("Baseline", None)] + list(ks.items()):
            res = fit_pipeline(Xtr, ytr, Xte, yte, k, mn, seed)
            rows.append(dict(seed=seed, model=mn, exp=exp, **res))
R = pd.DataFrame(rows)
R.to_pickle(OUT+"results_raw.pkl")

# -------- summary table
order = ["Baseline", "PCA-90", "PCA-95", "PCA-99"]
cols = ["n_feat", "evr", "recon", "acc", "prec", "rec", "f1", "train_s", "inf_us", "size_kb"]
summ = R.groupby(["model", "exp"])[cols].agg(["mean", "std"])
summ = summ.reindex(pd.MultiIndex.from_product([["LogReg", "RandomForest"], order]))
summ.to_csv(OUT+"summary_table.csv")
print(summ.xs("LogReg").round(4).to_string()); print(summ.xs("RandomForest").round(4).to_string())

# -------- statistics: paired tests vs baseline over seeds
stat_rows = []
for mn in ["LogReg", "RandomForest"]:
    b = R[(R.model == mn) & (R.exp == "Baseline")].sort_values("seed")
    for ex in order[1:]:
        c = R[(R.model == mn) & (R.exp == ex)].sort_values("seed")
        diff = c.f1.values - b.f1.values
        t, p = stats.ttest_rel(c.f1.values, b.f1.values)
        try: wp = stats.wilcoxon(c.f1.values, b.f1.values).pvalue
        except Exception: wp = np.nan
        stat_rows.append(dict(model=mn, exp=ex, dF1_mean=diff.mean(), dF1_std=diff.std(ddof=1),
                              t=t, p_ttest=p, p_wilcoxon=wp, wins=int((diff > 0).sum()), losses=int((diff < 0).sum())))
S = pd.DataFrame(stat_rows); S.to_csv(OUT+"stats_table.csv", index=False); print(S.round(4).to_string())

# -------- seed 0 split used for diagnostic figures
Xtr, Xte, ytr, yte = train_test_split(X.values, y, test_size=.3, stratify=y, random_state=0)
sc = StandardScaler().fit(Xtr); Ztr, Zte = sc.transform(Xtr), sc.transform(Xte)
pca = PCA().fit(Ztr)
evr = pca.explained_variance_ratio_; cum = np.cumsum(evr)
print("k90,k95,k99 =", [k_for(Ztr, t) for t in (.9, .95, .99)])
print("evr", evr.round(4))

# FIG 1: covariance (raw) and correlation (= covariance of standardised) heatmaps
fig, ax = plt.subplots(1, 2, figsize=(10, 4.2))
sns.heatmap(np.cov(Xtr.T), ax=ax[0], cmap="coolwarm", center=0, xticklabels=names, yticklabels=names,
            cbar_kws={"shrink": .7}); ax[0].set_title("(a) Raw covariance (units dominate)")
sns.heatmap(np.cov(Ztr.T), ax=ax[1], cmap="coolwarm", center=0, vmin=-1, vmax=1, xticklabels=names,
            yticklabels=False, cbar_kws={"shrink": .7}); ax[1].set_title("(b) Covariance of standardised data = correlation")
plt.setp(ax[0].get_xticklabels(), rotation=90, fontsize=6); plt.setp(ax[0].get_yticklabels(), fontsize=6)
plt.setp(ax[1].get_xticklabels(), rotation=90, fontsize=6)
plt.savefig(FIG + "cov_heatmap.png"); plt.close()

# FIG 2: scree + cumulative
fig, ax = plt.subplots(1, 2, figsize=(9, 3.2))
ax[0].plot(range(1, d+1), evr, "o-"); ax[0].set_xlabel("Principal component"); ax[0].set_ylabel("Explained variance ratio")
ax[0].set_title("Scree plot"); ax[0].grid(alpha=.3)
ax[1].plot(range(1, d+1), cum, "o-")
for t, c in [(.90, "g"), (.95, "orange"), (.99, "r")]:
    k = k_for(Ztr, t); ax[1].axhline(t, color=c, ls="--", lw=.8); ax[1].axvline(k, color=c, ls=":", lw=.8)
    ax[1].text(d-.3, t-.025, f"{int(t*100)}% → k={k}", ha="right", color=c, fontsize=8)
ax[1].set_xlabel("Number of components"); ax[1].set_ylabel("Cumulative explained variance")
ax[1].set_title("Cumulative explained variance"); ax[1].grid(alpha=.3)
plt.savefig(FIG + "scree_cumvar.png"); plt.close()

# FIG 3: loadings heatmap (standardised) + standardised-vs-raw comparison
pca_raw = PCA().fit(Xtr)
evr_raw = pca_raw.explained_variance_ratio_
fig, ax = plt.subplots(1, 2, figsize=(10, 4.2), gridspec_kw=dict(width_ratios=[1, 1]))
sns.heatmap(pca.components_[:6].T, ax=ax[0], cmap="coolwarm", center=0, yticklabels=names,
            xticklabels=[f"PC{i+1}" for i in range(6)], annot=True, fmt=".2f", annot_kws={"size": 6})
ax[0].set_title("(a) Loadings, standardised data")
sns.heatmap(pca_raw.components_[:6].T, ax=ax[1], cmap="coolwarm", center=0, yticklabels=False,
            xticklabels=[f"PC{i+1}" for i in range(6)], annot=True, fmt=".2f", annot_kws={"size": 6})
ax[1].set_title("(b) Loadings, raw (unscaled) data")
plt.savefig(FIG + "loadings.png"); plt.close()
print("RAW  PCA cum var:", np.cumsum(evr_raw)[:5].round(4), " k90/95/99 raw:",
      [int(np.searchsorted(np.cumsum(evr_raw), t)+1) for t in (.9, .95, .99)])
print("Top |loading| per PC (standardised):")
for i in range(4):
    idx = np.argsort(-np.abs(pca.components_[i]))[:4]
    print(f" PC{i+1} ({evr[i]*100:.1f}%):", [(names[j], round(pca.components_[i][j], 2)) for j in idx])
print("Top |loading| per PC (raw):")
for i in range(3):
    idx = np.argsort(-np.abs(pca_raw.components_[i]))[:3]
    print(f" PC{i+1} ({evr_raw[i]*100:.1f}%):", [(names[j], round(pca_raw.components_[i][j], 2)) for j in idx])
# last components (where faults hide)
for i in range(d-3, d):
    idx = np.argsort(-np.abs(pca.components_[i]))[:3]
    print(f" PC{i+1} ({evr[i]*100:.2f}%):", [(names[j], round(pca.components_[i][j], 2)) for j in idx])

# FIG 4: original vs reduced visualisation
cls = ["normal", "bearing wear", "overheat", "encoder fault"][:len(np.unique(y))]; col = ["tab:gray", "tab:blue", "tab:red", "tab:green"]; NC = len(cls)
P = pca.transform(Zte)
fig, ax = plt.subplots(1, 3, figsize=(12, 3.6))
for c in range(NC):
    m = yte == c
    ax[0].scatter(Xte[m, names.index("wheel_speed_L")], Xte[m, names.index("encoder_vel_L")], s=4, c=col[c], label=cls[c], alpha=.5)
    ax[1].scatter(P[m, 0], P[m, 1], s=4, c=col[c], alpha=.5)
    ax[2].scatter(P[m, 0], P[m, d-1], s=4, c=col[c], alpha=.5)
ax[0].set_xlabel("wheel_speed_L"); ax[0].set_ylabel("encoder_vel_L"); ax[0].set_title("(a) Two original features")
ax[1].set_xlabel("PC1"); ax[1].set_ylabel("PC2"); ax[1].set_title("(b) First two PCs (what PCA-90 keeps)")
ax[2].set_xlabel("PC1"); ax[2].set_ylabel(f"PC{d} (smallest variance)"); ax[2].set_title("(c) Last PC (discarded)")
ax[0].legend(markerscale=3, fontsize=7); plt.savefig(FIG + "orig_vs_reduced.png"); plt.close()

# FIG 5: reconstruction error vs k (test set, standardised space) + per-class recon error
ks_all = list(range(1, d+1))
rec_tot, rec_cls = [], []
for k in ks_all:
    p = PCA(n_components=k).fit(Ztr); Zr = p.inverse_transform(p.transform(Zte))
    err = (Zte - Zr)**2
    rec_tot.append(err.mean()); rec_cls.append([err[yte == c].mean() for c in range(NC)])
rec_cls = np.array(rec_cls)
fig, ax = plt.subplots(1, 2, figsize=(9, 3.2))
ax[0].plot(ks_all, rec_tot, "o-"); ax[0].set_yscale("log"); ax[0].set_xlabel("k components"); ax[0].set_ylabel("Test MSE (standardised units)")
ax[0].set_title("Reconstruction error"); ax[0].grid(alpha=.3)
for kk, c in zip((k_for(Ztr, .9), k_for(Ztr, .95), k_for(Ztr, .99)), ("g", "orange", "r")): ax[0].axvline(kk, color=c, ls=":")
for c in range(NC): ax[1].plot(ks_all, rec_cls[:, c], "o-", ms=3, c=col[c], label=cls[c])
ax[1].set_yscale("log"); ax[1].set_xlabel("k components"); ax[1].set_title("Reconstruction error per class"); ax[1].legend(fontsize=7); ax[1].grid(alpha=.3)
plt.savefig(FIG + "recon_error.png"); plt.close()

# FIG 6: sweep k = 1..d, F1 and per-class recall (answers "does more variance always help?")
sweep = []
for seed in SEEDS:
    a, b_, c_, d_ = train_test_split(X.values, y, test_size=.3, stratify=y, random_state=seed)
    for mn in ["LogReg", "RandomForest"]:
        for k in ks_all:
            r_ = fit_pipeline(a, c_, b_, d_, k, mn, seed)
            sweep.append(dict(seed=seed, model=mn, k=k, f1=r_["f1"], evr=r_["evr"],
                              **{f"rec_{cls[i]}": r_["per_class_recall"][i] for i in range(NC)}))
SW = pd.DataFrame(sweep); SW.to_pickle(OUT+"sweep.pkl")
fig, ax = plt.subplots(1, 3, figsize=(12, 3.3))
for mn, ls in [("LogReg", "-"), ("RandomForest", "--")]:
    g = SW[SW.model == mn].groupby("k").f1.agg(["mean", "std"])
    ax[0].errorbar(g.index, g["mean"], g["std"], ls=ls, marker="o", ms=3, capsize=2, label=mn)
base_f1 = R[(R.exp == "Baseline")].groupby("model").f1.mean()
for mn, c in [("LogReg", "C0"), ("RandomForest", "C1")]: ax[0].axhline(base_f1[mn], color=c, lw=.6, ls=":")
ax[0].set_xlabel("k components"); ax[0].set_ylabel("Macro-F1 (10 seeds)"); ax[0].set_title("(a) F1 vs k (dotted = baseline)"); ax[0].legend(fontsize=7); ax[0].grid(alpha=.3)
g = SW[SW.model == "LogReg"].groupby("k")[[f"rec_{c}" for c in cls]].mean()
for i, c in enumerate(cls): ax[1].plot(g.index, g[f"rec_{c}"], "o-", ms=3, c=col[i], label=c)
ax[1].set_xlabel("k components"); ax[1].set_ylabel("Recall"); ax[1].set_title("(b) Per-class recall, LogReg"); ax[1].legend(fontsize=7); ax[1].grid(alpha=.3)
g = SW[SW.model == "RandomForest"].groupby("k")[[f"rec_{c}" for c in cls]].mean()
for i, c in enumerate(cls): ax[2].plot(g.index, g[f"rec_{c}"], "o-", ms=3, c=col[i], label=c)
ax[2].set_xlabel("k components"); ax[2].set_title("(c) Per-class recall, RandomForest"); ax[2].grid(alpha=.3)
plt.savefig(FIG + "f1_vs_k.png"); plt.close()
print(SW[SW.model == "LogReg"].groupby("k")[["f1"] + [f"rec_{c}" for c in cls]].mean().round(3).to_string())
print(SW[SW.model == "RandomForest"].groupby("k")[["f1"] + [f"rec_{c}" for c in cls]].mean().round(3).to_string())

# FIG 7: performance comparison + compute
fig, ax = plt.subplots(1, 3, figsize=(12, 3.2))
w = .38
for j, mn in enumerate(["LogReg", "RandomForest"]):
    sub = R[R.model == mn].drop(columns=["per_class_recall","model"]).groupby("exp").agg(["mean", "std"]).reindex(order)
    ax[0].bar(np.arange(4) + (j-.5)*w, sub[("f1", "mean")], w, yerr=sub[("f1", "std")], capsize=2, label=mn)
    ax[1].bar(np.arange(4) + (j-.5)*w, sub[("train_s", "mean")]*1e3, w, yerr=sub[("train_s", "std")]*1e3, capsize=2, label=mn)
    ax[2].bar(np.arange(4) + (j-.5)*w, sub[("inf_us", "mean")], w, yerr=sub[("inf_us", "std")], capsize=2, label=mn)
for a, t in zip(ax, ["Macro-F1 (mean ± sd, 10 seeds)", "Train time incl. scaling+PCA (ms)", "Inference (µs / sample)"]):
    a.set_xticks(range(4)); a.set_xticklabels(order); a.set_title(t); a.grid(alpha=.3, axis="y")
ax[0].set_ylim(.5, 1.0); ax[0].legend(fontsize=7)
plt.savefig(FIG + "performance.png"); plt.close()

# ---------------- Standardisation effect on the ML task
std_rows = []
for seed in SEEDS:
    a, b_, c_, d_ = train_test_split(X.values, y, test_size=.3, stratify=y, random_state=seed)
    for stdz in (True, False):
        Zt = StandardScaler(with_std=stdz).fit(a).transform(a)
        kk = int(np.searchsorted(np.cumsum(PCA().fit(Zt).explained_variance_ratio_), .95) + 1)
        r_ = fit_pipeline(a, c_, b_, d_, kk, "LogReg", seed, standardise=stdz)
        r2 = fit_pipeline(a, c_, b_, d_, kk, "RandomForest", seed, standardise=stdz)
        std_rows.append(dict(seed=seed, standardise=stdz, k95=kk, f1_logreg=r_["f1"], f1_rf=r2["f1"]))
ST = pd.DataFrame(std_rows); print(ST.groupby("standardise").mean().round(4).to_string()); ST.to_csv(OUT+"std_effect.csv", index=False)

# ---------------- Failure-case diagnosis: how much of the fault signal lives in discarded PCs?
# Fisher-style discriminability of each PC (ANOVA F) vs its variance share
Ftr = pca.transform(Ztr)
Fs = [stats.f_oneway(*[Ftr[ytr == c, i] for c in range(NC)]).statistic for i in range(d)]
fig, ax = plt.subplots(figsize=(4.5, 3.2))
ax.bar(range(1, d+1), Fs, color="tab:purple"); ax.set_yscale("log"); ax.set_xlabel("Principal component"); ax.set_ylabel("ANOVA F (class separation)")
ax2 = ax.twinx(); ax2.plot(range(1, d+1), evr*100, "k.-"); ax2.set_ylabel("Explained variance (%)")
ax.set_title("Variance ≠ class information"); plt.savefig(FIG + "variance_vs_F.png"); plt.close()
print("ANOVA F per PC:", np.round(Fs, 1))
print("Top 3 PCs by F:", (np.argsort(Fs)[::-1][:3] + 1).tolist())
