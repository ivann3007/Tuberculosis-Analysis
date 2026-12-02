import pandas as pd 
from matplotlib import pylot as plt 
df=pd.read_csv("tuberculosis-incidence.csv" , skiprows=1,
                names=["Gebiet", "Code", "Jahr", "Inzidenz pro 100.000 Einwoohner"])
print (df.head())