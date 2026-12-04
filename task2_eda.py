import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df=pd.read_csv("StudentsPerformance.csv")
print("\nfirst five rows")
print(df.head())

print("\nDataset Information")
print(df.info())
print("\nDataset shape")
print(df.shape)
print("\nColumn names")
print(df.columns)
print("\nStatistical summary")
print(df.describe())

print("\nMissing values in Dataset")
print(df.isnull().sum())

print("\nDuplicated Records")
print(df.duplicated().sum())


df = df.drop_duplicates()
df = df.dropna()
print("\nCleaned Dataset:")
print(df.head())
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())
print("\nData Cleaning Completed Successfully!")


df["Average Marks"] = (
    df["math score"] +
    df["reading score"] +
    df["writing score"]
) 

print("\nStudent Average Marks:")
print(df[[
    "math score",
    "reading score",
    "writing score",
    "Average Marks"
]].head())



print("\nHighest Average Marks:")
print(df["Average Marks"].max())

print("\nLowest Average Marks:")
print(df["Average Marks"].min())

print("\nOverall Average Marks:")
print(df["Average Marks"].mean())

print("\nMedian Marks:")
print(df["Average Marks"].median())



print("\nAverage Marks by Gender:")
gender_analysis = df.groupby("gender")["Average Marks"].mean()
print(gender_analysis)

print("\nMaths Score by Test Preparation:")

preparation_analysis = df.groupby(
    "test preparation course"
)["math score"].mean()

print(preparation_analysis)

# Step 13: Maths Score Distribution

plt.figure(figsize=(8, 5))

plt.hist(df["math score"], bins=10)

plt.title("Maths Score Distribution")
plt.xlabel("Maths Score")
plt.ylabel("Number of Students")

plt.savefig("maths_distribution.png")

plt.show()

# Step 14: Average Marks by Gender

plt.figure(figsize=(8, 5))

sns.barplot(
    data=df,
    x="gender",
    y="Average Marks"
)

plt.title("Average Marks by Gender")
plt.xlabel("Gender")
plt.ylabel("Average Marks")

plt.savefig("average_marks_gender.png")

plt.show()

# Step 15: Correlation Heatmap

plt.figure(figsize=(8, 5))

sns.heatmap(
    df[["math score", "reading score", "writing score"]].corr(),
    annot=True,
    cmap="coolwarm"
)

plt.title("Correlation Between Student Scores")

plt.savefig("correlation_heatmap.png")

plt.show()

# Step 16: Save Cleaned Dataset

df.to_csv("cleaned_dataset.csv", index=False)

print("\nCleaned Dataset Saved Successfully!")

# Step 17: Project Conclusion

print("\n========== PROJECT CONCLUSION ==========")

print("Exploratory Data Analysis completed successfully.")

print("The student performance dataset was analyzed.")

print("Data cleaning and statistical analysis were performed.")

print("Charts were created to understand student performance.")

print("The cleaned dataset was saved successfully.")

print("========================================")