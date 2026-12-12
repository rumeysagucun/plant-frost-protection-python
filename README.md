# Leaf Temperature Signal Processing and Cryoprotectant Dosage Calculation for Plant Frost Protection

**Course:** INF112 - MBG624 - Python (F26)  
**Team 0:** Rabia Eraslan, Feriha Şeyma Erdem, Ayşe Cemre Filiz, Elif Gök, Rümeysa Gücün

## Project Objective
Frost damage in plant cells depends not only on temperatures dropping below $0^\circ\text{C}$, but also on how fast the leaf surface cools down ($dT/dt$) and when ice crystals start forming. This project uses Python to filter noisy leaf temperature data, compute the cooling rate ($dT/dt$), detect freezing thresholds, and calculate the required cryoprotectant concentration to lower the cellular freezing point ($\Delta T_f$).

## Data Source
No external dataset was used. The 12-hour overnight temperature time-series data ($0\text{--}12\text{ hours}$) is synthetically generated in **Module 1** (`modul_1.py`) using `numpy` to model radiative leaf cooling offsets, exothermic freezing spikes, and sensor noise.

## Modules & Mathematical Formulas

1. **Temperature Signal Simulation (`modul_1.py`)**  
   Generates synthetic overnight air and leaf temperature data using exponential decay, `numpy.sin`, and `numpy.random.normal` for sensor noise.

2. **Digital Signal Filtering (`modul_2.py`)**  
   Designs a low-pass Butterworth filter (`scipy.signal.butter`) and applies it via `scipy.signal.filtfilt` to remove high-frequency wind and sensor interference.

3. **Cooling Rate & Threshold Detection (`modul_3.py`)**  
   Calculates the instantaneous cooling rate ($^\circ\text{C/hour}$) via `numpy.gradient` and uses `scipy.signal.find_peaks` with threshold checks to detect supercooling and exothermic freezing peaks:
   $$\frac{dT}{dt} \approx \text{gradient}(T_{\text{filtered}}, t)$$

4. **Freezing-Point Depression & Dosage Calculation (`modul_4.py`)**  
   Uses the freezing-point depression equation to calculate the cryoprotectant concentration ($C$) needed to lower the freezing point from $0.0^\circ\text{C}$ down to $-4.5^\circ\text{C}$ ($\Delta T_f = 4.5^\circ\text{C}$):
   $$\Delta T_f = k \cdot C$$
   * **Preventive Low-Dose Spraying:** Triggered when $T < +2.0^\circ\text{C}$ and cooling rate $> 1.5^\circ\text{C/hour}$ ($dT/dt < -1.5^\circ\text{C/hour}$).
   * **High-Dose Application:** Triggered when $T \le 0.0^\circ\text{C}$.

5. **Visualization Dashboard (`modul_5.py`)**  
   Creates a 3-panel plot (`matplotlib.pyplot.subplots`) showing:
   * **Panel 1:** Raw vs. filtered leaf temperature signals.
   * **Panel 2:** Cooling rate ($dT/dt$) over time with the $-1.5^\circ\text{C/hour}$ warning threshold line.
   * **Panel 3:** Unprotected ($0.0^\circ\text{C}$) vs. protected ($-4.5^\circ\text{C}$) freezing limits with red scatter markers for cryoprotectant application timestamps.

## Libraries Used
* `numpy`
* `scipy.signal`
* `matplotlib.pyplot`
