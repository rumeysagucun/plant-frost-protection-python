import numpy as np
from scipy.signal import find_peaks


def calculate_cooling_and_peaks(t, T_leaf_filtered):
    """
    Module 3: Calculates instantaneous cooling rate (dT/dt) and
    detects supercooling / freezing peak indices.
    """
    t = np.asarray(t, dtype=float).ravel()
    T_leaf_filtered = np.asarray(T_leaf_filtered, dtype=float).ravel()

    # Instantaneous cooling rate (°C/hour)
    dT_dt = np.gradient(T_leaf_filtered, t)

    # Detect exothermic freezing peaks below 0.5 °C
    all_peaks, _ = find_peaks(T_leaf_filtered, prominence=0.10)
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
