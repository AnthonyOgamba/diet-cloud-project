import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create folder for charts
os.makedirs("visualizations", exist_ok=True)

# Load dataset
df = pd.read_csv("All_Diets.csv")

print("Dataset loaded successfully")
print("Number of rows and columns:", df.shape)
print("\nDataset Preview:")
print(df.head())

# Clean text columns
df["Diet_type"] = df["Diet_type"].str.strip().str.title()
df["Cuisine_type"] = df["Cuisine_type"].str.strip().str.title()

# Handle missing numeric values
numeric_columns = ["Protein(g)", "Carbs(g)", "Fat(g)"]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")
    df[col].fillna(df[col].mean(), inplace=True)

# Average macronutrients by diet type
avg_macros = df.groupby("Diet_type")[numeric_columns].mean()

print("\nAverage Macronutrients by Diet Type:")
print(avg_macros)

# Top 5 protein-rich recipes for each diet type
top_protein = df.sort_values("Protein(g)", ascending=False).groupby("Diet_type").head(5)

print("\nTop 5 Protein-Rich Recipes for Each Diet Type:")
print(top_protein[["Diet_type", "Recipe_name", "Cuisine_type", "Protein(g)"]])

# Diet type with highest average protein
highest_protein_diet = avg_macros["Protein(g)"].idxmax()
highest_protein_value = avg_macros["Protein(g)"].max()

print("\nDiet Type with Highest Average Protein:")
print(f"{highest_protein_diet}: {highest_protein_value:.2f}g")

# Most common cuisine for each diet type
common_cuisine = df.groupby("Diet_type")["Cuisine_type"].agg(lambda x: x.mode()[0])

print("\nMost Common Cuisine for Each Diet Type:")
print(common_cuisine)

# Add ratio metrics
df["Protein_to_Carbs_ratio"] = df["Protein(g)"] / df["Carbs(g)"].replace(0, 1)
df["Carbs_to_Fat_ratio"] = df["Carbs(g)"] / df["Fat(g)"].replace(0, 1)

print("\nRatio Columns Added Successfully")
print(df[["Diet_type", "Recipe_name", "Protein_to_Carbs_ratio", "Carbs_to_Fat_ratio"]].head())

# Save cleaned dataset
df.to_csv("cleaned_All_Diets.csv", index=False)

# Bar chart: Average Protein
plt.figure(figsize=(10, 6))
sns.barplot(x=avg_macros.index, y=avg_macros["Protein(g)"])
plt.title("Average Protein by Diet Type")
plt.xlabel("Diet Type")
plt.ylabel("Average Protein (g)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("visualizations/average_protein_by_diet.png")
plt.show()

# Bar chart: Average Carbs
plt.figure(figsize=(10, 6))
sns.barplot(x=avg_macros.index, y=avg_macros["Carbs(g)"])
plt.title("Average Carbohydrates by Diet Type")
plt.xlabel("Diet Type")
plt.ylabel("Average Carbs (g)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("visualizations/average_carbs_by_diet.png")
plt.show()

# Bar chart: Average Fat
plt.figure(figsize=(10, 6))
sns.barplot(x=avg_macros.index, y=avg_macros["Fat(g)"])
plt.title("Average Fat by Diet Type")
plt.xlabel("Diet Type")
plt.ylabel("Average Fat (g)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("visualizations/average_fat_by_diet.png")
plt.show()

# Heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(avg_macros, annot=True, fmt=".2f")
plt.title("Average Macronutrients by Diet Type")
plt.tight_layout()
plt.savefig("visualizations/macronutrient_heatmap.png")
plt.show()

# Scatter plot
plt.figure(figsize=(12, 6))
sns.scatterplot(
    data=top_protein,
    x="Cuisine_type",
    y="Protein(g)",
    hue="Diet_type"
)
plt.title("Top Protein-Rich Recipes by Cuisine")
plt.xlabel("Cuisine Type")
plt.ylabel("Protein (g)")
plt.xticks(rotation=60)
plt.tight_layout()
plt.savefig("visualizations/top_protein_scatter.png")
plt.show()

print("\nAnalysis complete.")
print("Charts saved inside the visualizations folder.")
print("Cleaned dataset saved as cleaned_All_Diets.csv.")
