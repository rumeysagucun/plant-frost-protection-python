# Leaf Temperature Signal Processing and Cryoprotectant Dosage Calculation

**Course:** INF112 - MBG624 - Python (F26)  
**Team 0:** Rabia Eraslan, Feriha Şeyma Erdem, Ayşe Cemre Filiz, Elif Gök, Rümeysa Gücün

## Project Overview
This project models nocturnal plant leaf cooling under frost conditions, filters high-frequency sensor noise, calculates instantaneous cooling rates ($dT/dt$), detects supercooling/freezing peaks, and computes optimal cryoprotectant dosages to prevent cellular frost damage.

## Data Source
No external database was used. All 12-hour nocturnal time-series datasets ($0\text{--}12\text{ hours}$) are synthetically generated in **Module 1** using `numpy` based on plant frost physiology principles (radiative cooling offsets, exothermic supercooling spikes, and Gaussian wind/sensor noise).

## Pipeline & Mathematical Formulas
1. **Signal Simulation (`modul_1.py`):** Generates synthetic nocturnal air and leaf temperatures using exponential decay, `numpy.sin`, and `numpy.random.normal`.
2. **Digital Filtering (`modul_2.py`):** Applies a zero-phase low-pass Butterworth filter (`scipy.signal.butter` & `scipy.signal.filtfilt`) to eliminate sensor noise.
3. **Cooling Rate & Peak Detection (`modul_3.py`):**
   $$\frac{dT}{dt} \approx \text{gradient}(T_{\text{filtered}}, t) \quad (^\circ\text{C/hour})$$
   Uses `numpy.gradient` for instantaneous cooling speed and `scipy.signal.find_peaks` with threshold filtering to detect exothermic freezing peaks.
4. **Freezing-Point Depression & Dosage (`modul_4.py`):**
   $$\Delta T_f = k \cdot C$$
   Triggers preventive low-dose application when $T < 2.0^\circ\text{C}$ and cooling rate $> 1.5^\circ\text{C/hour}$, and high-dose application at $T \le 0.0^\circ\text{C}$ to shift the freezing point down to $-4.5^\circ\text{C}$.
5. **Visualization Dashboard (`modul_5.py`):** Generates a 3-panel `matplotlib` summary figure (`.png`) comparing raw vs. filtered signals, cooling rates against the $-1.5^\circ\text{C/hour}$ threshold, and protected freezing limits.
