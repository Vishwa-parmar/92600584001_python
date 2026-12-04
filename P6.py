import pandas as pd

df_csv = pd.read_csv("products-100.csv")

print("DataFrame from CSV file:")
print(df_csv)

df_excel = pd.read_excel("Project-Management-Sample-Data.xlsx")

print("\nDataFrame from Excel file:")
print(df_excel)
