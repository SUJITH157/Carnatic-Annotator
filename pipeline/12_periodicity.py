# periodicity.py
import numpy as np

def autocorr_periodicity(freq_series, max_lag=200):
    # simple normalized autocorrelation for valid values
    x = np.array(freq_series)
    x = x[~np.isnan(x)]
    if len(x) < 10:
        return None
    x = x - x.mean()
    r = np.correlate(x, x, mode='full')
    mid = len(r)//2
    ac = r[mid:mid+max_lag]
    ac_norm = ac / (ac[0] + 1e-8)
    return ac_norm  # peaks in ac_norm indicate periodicity
