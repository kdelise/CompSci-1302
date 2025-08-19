import pandas as pd
import matplotlib.pyplot as plt
print()

df = pd.read_csv("car_info.csv")
print("Shape of the DataFrame:", df.shape)
print()

japanese_v6_cars = df[(df['origin'] == 'japan') & (df['cylinders'] == 6)]
print("Japanese cars with V6 engines:")
print(japanese_v6_cars['name'].tolist())
print()

missing_hp_cars = df[df['horsepower'].isna()]
print("Cars with missing horsepower data:")
print(missing_hp_cars['name'].tolist())
print()

cars_with_high_mpg = df[df['mpg'] >= 20]
print(f"Number of cars with mpg >= 20: {len(cars_with_high_mpg)}")
print()

car_with_highest_mpg = df.loc[df['mpg'].idxmax()]
print(f"Most fuel-efficient car: {car_with_highest_mpg['name']}")
print()

max_weight = df['weight'].max()
min_weight = df['weight'].min()
avg_weight = df['weight'].mean()
print(f"Minimum weight: {min_weight}, Maximum weight: {max_weight}, Average weight: {avg_weight:.2f}")
print()

df_cleaned = df.dropna()
print(f"Shape after removing the missing values: {df_cleaned.shape}")
print()

country_counts = df['origin'].value_counts()
plt.figure(figsize=(7, 7))
country_counts.plot(kind='pie', autopct='%1.1f%%', startangle=90, legend=False)
plt.title('Proportion of Cars Manufactured in Different Countries')
plt.ylabel('')
plt.show()

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 12))

ax1.scatter(df['weight'], df['mpg'], color='blue', label='MPG vs Weight')
ax1.set_xlabel('Weight')
ax1.set_ylabel('MPG')
ax1.set_title('MPG vs Weight')
ax1.legend()

ax2.plot(df['displacement'], df['mpg'], color='green', label='MPG vs Displacement')
ax2.set_xlabel('Displacement')
ax2.set_ylabel('MPG')
ax2.set_title('MPG vs Displacement')
ax2.legend()

plt.tight_layout()
plt.show()