"""Kabsch (SVD) rigid alignment: noise / distribution / outlier experiment.
Run:  python kabsch_experiment.py   (writes results.csv, summary.csv, 3 figures)
"""
import time, itertools
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ---------- geometry helpers ----------
def random_rotation(rng):
    q, r = np.linalg.qr(rng.normal(size=(3, 3)))
    q = q * np.sign(np.diag(r))
    if np.linalg.det(q) < 0:
        q[:, 0] *= -1
    return q

SCALES = {'spread': (1, 1, 1), 'planar': (1, 1, 0.01), 'collinear': (1, 0.01, 0.01)}

def make_cloud(kind, n):
    rng = np.random.default_rng(1000 + n)      # fixed cloud per (kind, n)
    return rng.uniform(-1, 1, (n, 3)) * np.array(SCALES[kind])

# ---------- Kabsch ----------
def kabsch(P, Q):
    """Least-squares R, t with Q ~ P @ R.T + t. Returns R, t, singular values of H."""
    pc, qc = P.mean(axis=0), Q.mean(axis=0)
    H = (P - pc).T @ (Q - qc)
    U, S, Vt = np.linalg.svd(H)                # stable SVD of the 3x3 matrix
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    d = 1.0 if d == 0 else d
    R = Vt.T @ np.diag([1.0, 1.0, d]) @ U.T
    t = qc - R @ pc
    return R, t, S

# ---------- metrics ----------
def rot_err_deg(R_true, R_est):
    c = (np.trace(R_true.T @ R_est) - 1.0) / 2.0
    return np.degrees(np.arccos(np.clip(c, -1.0, 1.0)))

def rmse(A, B):
    return np.sqrt(np.mean(np.sum((A - B) ** 2, axis=1)))

# ---------- one trial ----------
def run_trial(kind, n, sigma, out_frac, seed):
    rng = np.random.default_rng(seed)
    P = make_cloud(kind, n)
    R_true = random_rotation(rng)
    t_true = rng.uniform(-1, 1, 3)
    Q_clean = P @ R_true.T + t_true
    Q = Q_clean + rng.normal(0.0, sigma, Q_clean.shape)

    k = int(np.ceil(out_frac * n)) if out_frac > 0 else 0
    if k:
        idx = rng.choice(n, k, replace=False)
        dirs = rng.normal(size=(k, 3))
        dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
        Q[idx] += dirs * rng.uniform(0.5, 2.0, (k, 1))

    t0 = time.perf_counter()
    R_est, t_est, S = kabsch(P, Q)
    runtime = time.perf_counter() - t0

    Q_hat = P @ R_est.T + t_est
    return dict(rot_err_deg=rot_err_deg(R_true, R_est),
                trans_err=np.linalg.norm(t_true - t_est),
                rmse_obs=rmse(Q, Q_hat),          # what the algorithm can see
                rmse_clean=rmse(Q_clean, Q_hat),  # ground-truth fit quality
                runtime_s=runtime, s1=S[0], s2=S[1], s3=S[2], n_outliers=k)

# ---------- full factorial experiment ----------
NOISE = [0, 0.001, 0.01, 0.05, 0.1]
NS = [10, 50, 100, 500]
KINDS = list(SCALES)
OUT = [0.0, 0.05, 0.10, 0.20]
TRIALS = 30

def run_all():
    rows = []
    for ci, (kind, n, sig, of) in enumerate(itertools.product(KINDS, NS, NOISE, OUT)):
        for tr in range(TRIALS):
            r = run_trial(kind, n, sig, of, seed=[ci, tr])
            rows.append(dict(kind=kind, n=n, sigma=sig, out_frac=of, trial=tr, **r))
    return pd.DataFrame(rows)

# ---------- plots: metric vs noise, mean +/- std ----------
METRICS = [('rot_err_deg', 'Rotation error (deg)'),
           ('trans_err', 'Translation error'),
           ('rmse_obs', 'Alignment RMSE')]

def plot_vs_noise(df, out_frac=0.0, fname=None):
    d = df[df.out_frac == out_frac]
    fig, axes = plt.subplots(3, 3, figsize=(15, 11), sharex=True)
    for i, (m, label) in enumerate(METRICS):
        for j, kind in enumerate(KINDS):
            ax = axes[i, j]
            for n in NS:
                g = (d[(d.kind == kind) & (d.n == n)]
                     .groupby('sigma')[m].agg(['mean', 'std']).reindex(NOISE))
                ax.errorbar(range(len(NOISE)), g['mean'], yerr=g['std'],
                            marker='o', capsize=3, label=f'N={n}')
            ax.set_yscale('symlog', linthresh=1e-4)
            ax.set_xticks(range(len(NOISE))); ax.set_xticklabels(NOISE)
            if i == 0: ax.set_title(f'{kind}  (outliers {int(out_frac*100)}%)')
            if j == 0: ax.set_ylabel(label)
            if i == 2: ax.set_xlabel('noise std (sigma)')
    axes[0, 0].legend()
    fig.tight_layout()
    if fname: fig.savefig(fname, dpi=150)
    return fig

def plot_vs_outliers(df, sigma=0.01, fname=None):
    d = df[df.sigma == sigma]
    fig, axes = plt.subplots(1, 3, figsize=(15, 4))
    for ax, (m, label) in zip(axes, METRICS):
        for kind in KINDS:
            g = (d[(d.kind == kind) & (d.n == 100)]
                 .groupby('out_frac')[m].agg(['mean', 'std']))
            ax.errorbar(g.index * 100, g['mean'], yerr=g['std'], marker='o',
                        capsize=3, label=kind)
        ax.set_xlabel('outliers (%)'); ax.set_ylabel(label); ax.set_yscale('log')
    axes[0].legend(); fig.tight_layout()
    if fname: fig.savefig(fname, dpi=150)
    return fig

# ---------- optional robust baseline ----------
def ransac_kabsch(P, Q, rng, iters=200, thr=0.1):
    best = None
    for _ in range(iters):
        idx = rng.choice(len(P), 3, replace=False)
        R, t, _ = kabsch(P[idx], Q[idx])
        inl = np.linalg.norm(Q - (P @ R.T + t), axis=1) < thr
        if best is None or inl.sum() > best.sum():
            best = inl
    if best.sum() < 3:
        return kabsch(P, Q)
    return kabsch(P[best], Q[best])

if __name__ == '__main__':
    rng = np.random.default_rng(0)
    P = make_cloud('spread', 100); Rt = random_rotation(rng); tt = rng.normal(size=3)
    Re, te, _ = kabsch(P, P @ Rt.T + tt)
    print('sanity: rot err (deg) =', rot_err_deg(Rt, Re), ' t err =', np.linalg.norm(tt - te))

    df = run_all()
    df.to_csv('results.csv', index=False)
    summary = (df.groupby(['kind', 'n', 'sigma', 'out_frac'])
                 [['rot_err_deg', 'trans_err', 'rmse_obs', 'rmse_clean', 'runtime_s', 's1', 's2', 's3']]
                 .agg(['mean', 'std']))
    summary.to_csv('summary.csv')
    plot_vs_noise(df, 0.0, 'fig_noise_no_outliers.png')
    plot_vs_noise(df, 0.1, 'fig_noise_10pct_outliers.png')
    plot_vs_outliers(df, 0.01, 'fig_outliers.png')
    plt.show()
