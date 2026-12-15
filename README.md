# BIST Sanayi Şirketlerinde Kredi Riski ve Altman Z-Score Analizi

Banka kurumsal kredi tahsis ve finansal denetim süreçlerinde kullanılan likidite, kaldıraç ve **Altman Z-Score** erken uyarı modelini 5 büyük BIST sanayi şirketinin (`ASELS`, `TUPRS`, `FROTO`, `EREGL`, `ARCLK`) `2026/09` KAP konsolide mali tabloları üzerinde uyguladığım çalışma.

## Veri ve Yöntem
- `2026/09` konsolide bilanço büyüklükleri ve son 12 aylık (`TTM`) gelir tablosu verileri (`veri/bist_sanayi_2026_09.csv`, Milyon TL) kullanıldı.
- `Cari Oran`, `Likit (Asit-Test) Oran`, `Net Borç / FAVÖK`, `Toplam Yükümlülük / Varlık (%)` ve halka açık imalat sanayi şirketleri için 5 bileşenli Altman Z-Score modeli hesaplandı:
  `Z = 1,2*X1 + 1,4*X2 + 3,3*X3 + 0,6*X4 + 1,0*X5`

## Özet Bulgular (2026/09)
- **Güvenli Bölge (`Z > 2,99`):** `ASELS` (`Z = 4,43`, `Net Borç/FAVÖK: 0,79x`) ve net nakit pozisyonundaki `TUPRS` (`Z = 3,67`, `Net Borç/FAVÖK: -1,12x`).
- **Gri / İzleme Bölgesi (`1,81 - 2,99`):** Yüksek aktif devir hızı (`1,69x`) sayesinde güvenli sınıra yakın seyreden `FROTO` (`Z = 2,88`).
- **Sektörel Yorum Farkı (`Z < 1,81`):** `EREGL` (`Z = 1,57`) ağır sanayi yapısı ve enflasyon muhasebesiyle büyüyen maddi duran varlık tabanı nedeniyle düşük Z-skoru üretse de `1,63x` cari oran ve `1,82x` `Net Borç/FAVÖK` ile güçlü likiditeye sahiptir. Buna karşılık `ARCLK` (`Z = 1,14`) `0,94x` cari oran (negatif net işletme sermayesi) ve `7,53x` `Net Borç/FAVÖK` ile gerçek kaldıraç baskısını yansıtmaktadır.

Çalıştırmak için: `python kredi_riski_analizi.py`
