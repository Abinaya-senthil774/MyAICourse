"""Reproduces the numbers quoted in the report from results.csv."""
import numpy as np, pandas as pd
pd.set_option('display.width', 200)
df = pd.read_csv('results.csv'); d = df[df.out_frac == 0]

print('max error, sigma=0:', d[d.sigma == 0][['rot_err_deg', 'trans_err', 'rmse_obs']].max().to_dict())
for m in ['rot_err_deg', 'trans_err', 'rmse_obs', 'rmse_clean']:
    print('\n', m, '(mean, no outliers)')
    print(d.pivot_table(index=['kind', 'n'], columns='sigma', values=m, aggfunc='mean').round(5))

print('\nsingular values (sigma=0, N=100)')
print(d[(d.sigma == 0) & (d.n == 100)].groupby('kind')[['s1', 's2', 's3']].mean().round(4))

print('\nlog-log slope of rotation error vs N')
for k in ['spread', 'planar', 'collinear']:
    for s in [0.001, 0.01, 0.05]:
        g = d[(d.kind == k) & (d.sigma == s)].groupby('n').rot_err_deg.mean()
        print(k, s, round(np.polyfit(np.log(g.index), np.log(g.values), 1)[0], 2))

print('\noutliers, sigma=0.01 (mean rot err, rmse_obs, rmse_clean, trans_err)')
o = df[df.sigma == 0.01]
for m in ['rot_err_deg', 'rmse_obs', 'rmse_clean', 'trans_err']:
    print(m); print(o.pivot_table(index=['kind', 'n'], columns='out_frac', values=m, aggfunc='mean').round(4))

print('\nruntime by N (s)'); print(d.groupby('n').runtime_s.mean())