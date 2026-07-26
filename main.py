import numpy as np
import pandas as pd

# LOADING DATA

# loading HDI data
df_HDI = pd.read_csv('hdi.csv')
df_HDI = df_HDI.drop(columns='World region according to OWID')
df_HDI = df_HDI[df_HDI['Year'] < 2020]

print(df_HDI.head())

# loading road mortality data
df_road = pd.read_csv('road_mortality.csv',index_col=False)

# # convert year columns to integers
df_road.columns = list(df_road.columns[:4]) + [int(col) for col in df_road.columns[4:]]
df_road = df_road.drop(columns=[col for col in df_road.columns[4:] if col < 2000])
df_road = df_road.drop(columns=[col for col in df_road.columns[4:] if col > 2019])
df_road = df_road.drop(columns="Indicator Name")
df_road = df_road.drop(columns="Indicator Code")

df_road = df_road.rename(columns={"Country Name": "Entity", "Country Code": "Code"})

df_road = df_road[df_road['Code'].isin(df_HDI['Code'])]

df_road.dropna(inplace=True)

print(df_road.head())