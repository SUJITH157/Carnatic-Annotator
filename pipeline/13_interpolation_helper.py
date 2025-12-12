# interpolation_helpers.py
import numpy as np
from scipy.interpolate import interp1d

def interp_segment_to_length(segment, target_len=50):
    segment = np.array(segment)
    if len(segment) == 0:
        return np.full(target_len, np.nan)
    x_orig = np.linspace(0, 1, len(segment))
    x_target = np.linspace(0, 1, target_len)
    valid = ~np.isnan(segment)
    if valid.sum() < 2:
        return np.full(target_len, np.nan)
    interp = interp1d(x_orig[valid], segment[valid], kind='linear', bounds_error=False, fill_value="extrapolate")
    interp_vals = interp(x_target)
    # keep NaNs where original had large NaN regions (optional)
    return interp_vals
