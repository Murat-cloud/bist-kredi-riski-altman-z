import os
import pandas as pd
import matplotlib.pyplot as plt

klasor = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(klasor, "veri", "bist_sanayi_2026_09.csv"))

df["cari_oran"] = df["donen_varliklar"] / df["kisa_vadeli_yuk"]
df["likit_oran"] = (df["donen_varliklar"] - df["stoklar"]) / df["kisa_vadeli_yuk"]
df["borc_aktif_%"] = (df["toplam_yukumlulukler"] / df["toplam_varliklar"]) * 100
df["net_borc_favok"] = df["net_borc"] / df["ttm_favok"]

df["X1"] = (df["donen_varliklar"] - df["kisa_vadeli_yuk"]) / df["toplam_varliklar"]
df["X2"] = df["birikmis_karlar"] / df["toplam_varliklar"]
df["X3"] = df["ttm_fvok"] / df["toplam_varliklar"]
df["X4"] = df["piyasa_degeri"] / df["toplam_yukumlulukler"]
df["X5"] = df["ttm_satislar"] / df["toplam_varliklar"]

df["altman_z"] = 1.2 * df["X1"] + 1.4 * df["X2"] + 3.3 * df["X3"] + 0.6 * df["X4"] + 1.0 * df["X5"]
df["bolge"] = df["altman_z"].apply(
    lambda z: "Guvenli Bolge" if z > 2.99 else ("Gri Bolge (Izleme)" if z >= 1.81 else "Finansal Stres (Yakin Izleme)")
)
df = df.sort_values("altman_z", ascending=False).reset_index(drop=True)

print(df[["kod", "cari_oran", "likit_oran", "net_borc_favok", "borc_aktif_%", "altman_z", "bolge"]].round(2).to_string(index=False))

plt.figure(figsize=(7.6, 4.3), dpi=160)
renk = ["#16a34a" if z > 2.99 else ("#d97706" if z >= 1.81 else "#dc2626") for z in df["altman_z"]]
cubuk = plt.bar(df["kod"], df["altman_z"], color=renk, width=0.48)
plt.axhline(2.99, color="#16a34a", linestyle="--", linewidth=1, label="Guvenli Sinir (2.99)")
plt.axhline(1.81, color="#dc2626", linestyle="--", linewidth=1, label="Stres Siniri (1.81)")
plt.ylabel("Altman Z-Score")
plt.title("BIST Sanayi Sirketleri Altman Z-Score Karsilastirmasi (2026/09)")
plt.ylim(0, max(df["altman_z"]) * 1.18)
plt.legend()
for b, z in zip(cubuk, df["altman_z"]):
    plt.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.08, f"{z:.2f}", ha="center", fontsize=9)
plt.tight_layout()
plt.savefig(os.path.join(klasor, "altman_z_skorlari.png"))
