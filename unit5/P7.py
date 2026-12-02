
import pandas as pd
import numpy as np

data = {
    'Name': ['Rahul', 'Priya', 'Aarav',
             'Sneha', 'Rohan'],
    'Course': ['MCA', 'BCA', 'MCA',
               'BCA', 'MCA'],
    'Marks': [85, np.nan, 90, 75, np.nan],
    'Percentage': [85.5, 90.2, np.nan, 78.5, 88.0]
}

df = pd.DataFrame(data)

print("Original Student Data:")
print(df)

print("\nAfter dropna():")
print(df.dropna())

print("\nAfter fillna(0):")
print(df.fillna(0))

df['Marks'] = df['Marks'].fillna(df['Marks'].mean())
df['Percentage'] = df['Percentage'].fillna(df['Percentage'].mean())

print("\nAfter filling missing Marks with mean:")
print(df)
