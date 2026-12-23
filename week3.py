
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ==================================
# STEP 1: LOAD THE DATASET
# ==================================

df = pd.read_csv("data.csv")

print("========== ORIGINAL DATASET ==========")
print(df)

# ==================================
# STEP 2: DATA INSPECTION
# ==================================

print("\n========== FIRST 5 ROWS ==========")
print(df.head())

print("\n========== DATASET INFORMATION ==========")
df.info()

print("\n========== STATISTICAL DESCRIPTION ==========")
print(df.describe())

print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

print("\n========== DUPLICATE ROWS ==========")
print(df.duplicated().sum())

# ==================================
# STEP 3: DATA CLEANING
# ==================================

# Remove duplicate rows
df.drop_duplicates(inplace=True)

# Clean quotation marks in Date column
df['Date'] = df['Date'].astype('string').str.replace(
    "'", "", regex=False
).str.strip()

# Convert Date into datetime format
df['Date'] = pd.to_datetime(
    df['Date'], format='mixed', errors='coerce'
)

# Fill missing Date values using forward fill
df['Date'] = df['Date'].ffill()

# Fill missing Calories with mean value
mean_calories = df['Calories'].mean()
df['Calories'] = df['Calories'].fillna(mean_calories)

# ==================================
# STEP 4: DISPLAY CLEANED DATASET
# ==================================

print("\n========== CLEANED DATASET ==========")
print(df)

print("\n========== MISSING VALUES AFTER CLEANING ==========")
print(df.isnull().sum())

print("\n========== DUPLICATES AFTER CLEANING ==========")
print(df.duplicated().sum())

# ==================================
# STEP 5: SAVE CLEANED DATASET
# ==================================

df.to_csv("cleaned_data.csv", index=False)

print("\nCleaned dataset saved successfully!")


# ==================================
# STEP 6: FILTERING ROWS
# ==================================

print("\n========== FILTERED DATA ==========")

# Select records where Duration is 60 or more
filtered_data = df[df['Duration'] >= 60]

print(filtered_data)

# Filter records where Calories are greater than 300
print("\n========== HIGH CALORIE RECORDS ==========")

high_calorie = df[df['Calories'] > 300]

print(high_calorie)

# ==================================
# STEP 7: CREATE NEW COLUMNS
# ==================================

# Calculate calories burned per minute
df['Calories_Per_Minute'] = (
    df['Calories'] / df['Duration']
).round(2)

# Categorise exercise duration
df['Duration_Category'] = np.where(
    df['Duration'] >= 60,
    'Long Duration',
    'Short Duration'
)

# Calculate difference between maximum and average pulse
df['Pulse_Difference'] = df['Maxpulse'] - df['Pulse']

print("\n========== DATASET WITH NEW COLUMNS ==========")
print(df)

# ==================================
# STEP 8: SAVE UPDATED DATASET
# ==================================

df.to_csv("final_cleaned_data.csv", index=False)

print("\nFinal dataset saved successfully!")


# ==================================
# STEP 9: DATA VISUALISATION
# ==================================

# 1. Duration Distribution
plt.figure(figsize=(8, 5))
plt.hist(df['Duration'], bins=10, edgecolor='black')
plt.title("Distribution of Exercise Duration")
plt.xlabel("Duration (Minutes)")
plt.ylabel("Number of Records")
plt.tight_layout()
plt.savefig("duration_distribution.png")
plt.show()

# 2. Calories Burned
plt.figure(figsize=(10, 5))
plt.plot(df['Date'], df['Calories'], marker='o')
plt.title("Calories Burned Over Time")
plt.xlabel("Date")
plt.ylabel("Calories")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("calories_over_time.png")
plt.show()

# 3. Pulse Comparison
plt.figure(figsize=(8, 5))
plt.scatter(df['Pulse'], df['Maxpulse'])
plt.title("Average Pulse vs Maximum Pulse")
plt.xlabel("Average Pulse")
plt.ylabel("Maximum Pulse")
plt.tight_layout()
plt.savefig("pulse_comparison.png")
plt.show()

# 4. Correlation Heatmap
plt.figure(figsize=(8, 5))
sns.heatmap(
    df[['Duration', 'Pulse', 'Maxpulse', 'Calories']].corr(),
    annot=True,
    cmap='coolwarm'
)
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("correlation_heatmap.png")
plt.show()

print("\nAll visualisations generated successfully!")

# STEP 9: DATA VISUALISATION

# 1. Duration Distribution
plt.figure(figsize=(8, 5))
plt.hist(df['Duration'], bins=10, edgecolor='black')
plt.title("Distribution of Exercise Duration")
plt.xlabel("Duration (Minutes)")
plt.ylabel("Number of Records")
plt.tight_layout()
plt.savefig("duration_distribution.png")
plt.show()

# 2. Calories Burned Over Time
plt.figure(figsize=(10, 5))
plt.plot(df['Date'], df['Calories'], marker='o')
plt.title("Calories Burned Over Time")
plt.xlabel("Date")
plt.ylabel("Calories")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("calories_over_time.png")
plt.show()

# 3. Pulse Comparison
plt.figure(figsize=(8, 5))
plt.scatter(df['Pulse'], df['Maxpulse'])
plt.title("Average Pulse vs Maximum Pulse")
plt.xlabel("Average Pulse")
plt.ylabel("Maximum Pulse")
plt.tight_layout()
plt.savefig("pulse_comparison.png")
plt.show()

# 4. Correlation Heatmap
plt.figure(figsize=(8, 5))
sns.heatmap(
    df[['Duration', 'Pulse', 'Maxpulse', 'Calories']].corr(),
    annot=True,
    cmap='coolwarm'
)
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("correlation_heatmap.png")
plt.show()

print("\nAll visualisations generated successfully!")