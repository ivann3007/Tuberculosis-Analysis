import pandas as pd
import matplotlib.pyplot as plt

# 1. Rohdaten importieren
df = pd.read_csv("tuberculosis-incidence.csv")

# 2. Spalten umbenennen
df.columns = ["Gebiet", "Code", "Jahr", "Inzidenz"]

# 3. Daten kontrollieren
print("Erste fünf Zeilen:")
print(df.head())
print("\nDatensatz-Grösse:")
print(df.shape)
print("\nFehlende Werte:")
print(df.isnull().sum())
print("\nStatistische Übersicht:")

print(df["Inzidenz"].describe())
# 4. Zeitraum 2014 bis 2024 auswählen
df_zeitraum = df[df["Jahr"].between(2014, 2024)]

# 5. Nur Länder auswählen
df_laender = df_zeitraum[
  df_zeitraum["Code"].str.len() == 3
].copy()

# 6. Pivot-Tabelle erstellen
pivot = df_laender.pivot(
  index="Gebiet",
  columns="Jahr",
  values="Inzidenz"
)

# 7. Veränderung zwischen 2014 und 2024 berechnen
# Länder mit sehr tiefer Inzidenz (< 10 im Jahr 2014) ausschliessen,
# da kleine Schwankungen dort zu extremen Prozentwerten führen
vergleich = pivot[[2014, 2024]].copy()
vergleich = vergleich[vergleich[2014] >= 10]
vergleich["Differenz"] = vergleich[2024] - vergleich[2014]
vergleich["Veränderung_%"] = (
  vergleich["Differenz"] / vergleich[2014] * 100
).round(2)

# 8. Länder mit stärkstem Rückgang anzeigen
rueckgang = vergleich.sort_values("Veränderung_%")
print("\n10 Länder mit dem stärksten prozentualen Rückgang:")
print(rueckgang.head(10))

# 9. Ergebnisse speichern
rueckgang.to_csv("tuberkulose-ergebnisse.csv")

# 10. Diagramm erstellen
rueckgang.head(10)["Veränderung_%"].sort_values(ascending=False).plot(
  kind="barh",
  figsize=(12, 6),
  color="steelblue",
)

plt.title("Stärkster prozentualer Rückgang der Tuberkulose-Inzidenz (2014–2024)")
plt.ylabel("Land")
plt.xlabel("Veränderung in Prozent (2014–2024)")
plt.tight_layout()

plt.savefig("tuberkulose-diagramm.png")
plt.show()
