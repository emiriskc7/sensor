from pathlib import Path

import numpy as np
import pandas as pd


class SensorAnalizi:
    def __init__(self, csv_dosyasi):
        self.veriler = pd.read_csv(csv_dosyasi)

    def sonuclari_hesapla(self):
        hizlar = pd.to_numeric(self.veriler["hiz_km_s"])
        mesafeler = pd.to_numeric(self.veriler["engel_mesafesi_m"])

        if len(hizlar) == 0:
            raise ValueError("CSV dosyasında en az bir veri satırı olmalıdır.")

        hizlar_gecerli = np.isfinite(hizlar).all()
        mesafeler_gecerli = np.isfinite(mesafeler).all()
        if not hizlar_gecerli or not mesafeler_gecerli:
            raise ValueError("Hız ve mesafe değerleri boş veya geçersiz olamaz.")

        ortalama_hiz = np.mean(hizlar)
        en_yakin_engel = np.min(mesafeler)
        return ortalama_hiz, en_yakin_engel


def main():
    csv_dosyasi = Path(__file__).with_name("sensor_verileri.csv")
    analiz = SensorAnalizi(csv_dosyasi)
    ortalama_hiz, en_yakin_engel = analiz.sonuclari_hesapla()

    print(f"Ortalama hız: {ortalama_hiz:.2f} km/s")
    print(f"En yakın engel: {en_yakin_engel:.2f} m")


if __name__ == "__main__":
    main()
