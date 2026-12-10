import pandas as pd

# Load dataset
df = pd.read_csv("dataset/Mall_Customers.csv")

# Remove duplicate rows
df = df.drop_duplicates()

# Handle missing values
df = df.dropna()

# Clean column names
df.columns = df.columns.str.strip()

# Save cleaned dataset
df.to_csv("cleaned_mall_customers.csv", index=False)

print("Data cleaning completed!")
print("Final dataset shape:", df.shape)
print(df.head())
# STEP 6: DATA ANALYSIS

import pandas as pd

# Load cleaned dataset
df = pd.read_csv("cleaned_mall_customers.csv")

# Average age
print("Average Age:")
print(df["Age"].mean())

# Average annual income
print("\nAverage Annual Income:")
print(df["Annual Income (k$)"].mean())

# Average spending score
print("\nAverage Spending Score:")
print(df["Spending Score (1-100)"].mean())

# Gender count
print("\nGender Count:")
print(df["Gender"].value_counts())

# Highest spending score
print("\nHighest Spending Score:")
print(df["Spending Score (1-100)"].max())

# Lowest spending score
print("\nLowest Spending Score:")
print(df["Spending Score (1-100)"].min())
import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("cleaned_mall_customers.csv")

# Graph 1: Customer Age Distribution
plt.figure(figsize=(8, 5))
plt.hist(df["Age"], bins=10)
plt.title("Customer Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Customers")
plt.savefig("age_distribution.png")
plt.show()

# Graph 2: Annual Income vs Spending Score
plt.figure(figsize=(8, 5))
plt.scatter(df["Annual Income (k$)"],
            df["Spending Score (1-100)"])
plt.title("Income vs Spending Score")
plt.xlabel("Annual Income (k$)")
plt.ylabel("Spending Score")
plt.savefig("income_spending.png")
plt.show()

# Graph 3: Gender Distribution
gender_count = df["Gender"].value_counts()

plt.figure(figsize=(8, 5))
plt.bar(gender_count.index, gender_count.values)
plt.title("Gender Distribution")
plt.xlabel("Gender")
plt.ylabel("Number of Customers")
plt.savefig("gender_distribution.png")
plt.show()

print("All graphs created successfully!")