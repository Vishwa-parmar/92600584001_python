
import pandas as pd

data = {
    'Name': ['Rahul', 'Priya', 'Aarav', 'Sneha', 'Rohan'],
    'Age': [21, 22, 20, 23, 21],
    'Marks': [85, 90, 75, 95, 80]
}

df = pd.DataFrame(data)

print("Student Data:")
print(df)

print("\nFirst 5 rows:")
print(df.head())

print("\nDataFrame Information:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

print("\nColumn Names:")
print(df.columns)

print("\nAverage Marks:", df['Marks'].mean())

print("Maximum Marks:", df['Marks'].max())
print("Minimum Marks:", df['Marks'].min())

print("\nStudents Sorted by Marks:")
print(df.sort_values(by='Marks', ascending=False))

print("\nStudents scoring above 80:")
print(df[df['Marks'] > 80])
