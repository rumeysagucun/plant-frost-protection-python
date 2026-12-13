import numpy as np
from scipy.signal import find_peaks


def calculate_cooling_and_peaks(t, T_leaf_filtered):
    """
    Module 3: Calculates instantaneous cooling rate (dT/dt) and
    detects supercooling / freezing peak indices.

    Parameters:
        t (1D np.array): Time vector in hours (0-12 h).
        T_leaf_filtered (1D np.array): Filtered leaf temperature in °C.

    Returns:
        dT_dt (1D np.array): Instantaneous cooling rate in °C/hour.
        peak_indices (1D np.array): Integer indices of exothermic freezing peaks.
    """
    # Ensure inputs are 1D NumPy arrays
    t = np.asarray(t, dtype=float).ravel()
    T_leaf_filtered = np.asarray(T_leaf_filtered, dtype=float).ravel()

    # Instantaneous cooling rate (°C/hour) using gradient to keep array length unchanged
    dT_dt = np.gradient(T_leaf_filtered, t)

    # Detect peaks with prominence >= 0.10 °C to ignore minor fluctuations
    all_peaks, _ = find_peaks(T_leaf_filtered, prominence=0.10)

    # Filter peaks occurring only near or below freezing (<= 0.5 °C)
    valid_peaks = [idx for idx in all_peaks if T_leaf_filtered[idx] <= 0.5]
    peak_indices = np.array(valid_peaks, dtype=int)

    return dT_dt, peak_indices


if __name__ == "__main__":
    # Sample test data (12 hours, 1-minute intervals)
    t = np.linspace(0, 12, 721)
    T_base = 6.0 * np.exp(-0.22 * t) - 2.5
    exothermic_spike = 0.6 * np.exp(-((t - 7.2) ** 2) / (2 * 0.15 ** 2))
    T_leaf_filtered = T_base + exothermic_spike

    dT_dt, peak_indices = calculate_cooling_and_peaks(t, T_leaf_filtered)

    print("Array length:", len(dT_dt))
    print("Min cooling rate (°C/h):", round(float(np.min(dT_dt)), 3))
    print("Peak indices:", peak_indices)
    if len(peak_indices) > 0:
        print("Peak time (h):", np.round(t[peak_indices], 2))
        print("Peak temp (°C):", np.round(T_leaf_filtered[peak_indices], 2))
