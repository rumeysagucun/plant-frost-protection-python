import numpy as np
from scipy.signal import find_peaks


def calculate_cooling_and_peaks(t, T_leaf_filtered):
    """
    3. Modül: Anlık soğuma hızını (dT/dt) ve aşırı soğuma / ekzotermik
    donma tepe noktalarının indekslerini hesaplar.

    Girdiler:
        t (1D np.array): Zaman vektörü (birim: saat)
        T_leaf_filtered (1D np.array): Filtrelenmiş yaprak sıcaklığı (birim: °C)

    Çıktılar:
        dT_dt (1D np.array): Anlık soğuma hızı (birim: °C/saat)
        peak_indices (1D np.array): Donma tepe noktalarının tam sayı indeksleri
    """
    # Girdilerin kesinlikle 1 boyutlu NumPy dizisi olmasını sağlayalım
    t = np.asarray(t, dtype=float).ravel()
    T_leaf_filtered = np.asarray(T_leaf_filtered, dtype=float).ravel()

    # 1. Anlık soğuma hızı (dT/dt) hesabı (°C/saat)
    # np.gradient, çıktı dizisinin T_leaf_filtered ile aynı uzunlukta olmasını sağlar
    dT_dt = np.gradient(T_leaf_filtered, t)

    # 2. Aşırı soğuma / ekzotermik donma tepe noktalarının tespiti
    # prominence=0.10: Küçük kalıntı dalgalanmaları eler, belirgin ekzotermik sıçramaları yakalar
    all_peaks, _ = find_peaks(T_leaf_filtered, prominence=0.10)

    # Eşik kontrolü: Sadece donma / aşırı soğuma bölgesindeki (T <= 0.5 °C) tepeleri alalım
    valid_peaks = [idx for idx in all_peaks if T_leaf_filtered[idx] <= 0.5]

    # Çıktının 1D tam sayı (int) NumPy dizisi olmasını garantileyelim
    peak_indices = np.array(valid_peaks, dtype=int)

    return dT_dt, peak_indices


# =====================================================================
# TEST BLOĞU (Önceki modülden gelecek veriler için örnek dizilerle test)
# =====================================================================
if __name__ == "__main__":
    # Yönergedeki gibi önceki modülden gelecek verilerle aynı isimde geçici diziler
    t = np.linspace(0, 12, 721)  # 0-12 saat arası (her dakika 1 ölçüm)
    T_base = 6.0 * np.exp(-0.22 * t) - 2.5
    exothermic_spike = 0.6 * np.exp(-((t - 7.2) ** 2) / (2 * 0.15 ** 2))
    T_leaf_filtered = T_base + exothermic_spike

    # Fonksiyonu çalıştır
    dT_dt, peak_indices = calculate_cooling_and_peaks(t, T_leaf_filtered)

    # Doğrulama çıktıları
    print("T_leaf_filtered uzunluğu :", len(T_leaf_filtered))
    print("dT_dt uzunluğu           :", len(dT_dt))
    print("dT_dt boyut sayısı (1D)  :", dT_dt.ndim)
    print("En hızlı soğuma (°C/saat):", round(float(np.min(dT_dt)), 3))
    print("peak_indices             :", peak_indices)
    print("peak_indices veri tipi   :", peak_indices.dtype)
    if len(peak_indices) > 0:
        print("Donma tepesi saati       :", np.round(t[peak_indices], 2))
        print("Donma tepesi sıcaklığı   :", np.round(T_leaf_filtered[peak_indices], 2))

