import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

def read_csv(file_path):
    # Load the dataset using pandas.
    data = pd.read_csv(file_path)
    return data

# Display the first few rows of the dataset using .head() to inspect the data
iris_data = read_csv("iris_dataset.csv")
print(iris_data.head())

#Explore the structure of the dataset by checking the data types and any missing values.
print(iris_data.dtypes)
print("\nMissing values in each column:")
print(iris_data.isnull().sum())

#Clean the dataset by either filling or dropping any missing values.
iris_data = iris_data.dropna()  # Dropping rows with missing values
print("\nInfo summary after dropping missing values:")
print(iris_data.info())

#Compute the basic statistics of the numerical columns (e.g., mean, median, standard deviation) using .describe().
print("\nBasic statistics of numerical columns:")
print(iris_data.describe())

#Perform groupings on a categorical column (e.g., class) and compute the (e.g., mean, count) for each group.
grouped_data = iris_data.groupby('class').mean()
print("\nMean values for each class:")
print(grouped_data)

#Identify any patterns or interesting findings from your analysis.
print("\nPatterns and interesting findings:")
print("1. The dataset contains 150 samples with 5 columns: sepal_length, sepal_width, petal_length, petal_width, and class.")
print("2. There are no missing values in the dataset after cleaning.")
print("3. The mean values for each class show distinct differences in sepal and petal dimensions, which can help in species identification.")
print("4. The standard deviation values indicate variability within each species.")

#Line chart showing trends 
plt.figure(figsize=(10, 6))
plt.plot(iris_data.index, iris_data['sepal length'], label='Sepal Length', color='blue')
plt.plot(iris_data.index, iris_data['sepal width'], label='Sepal Width', color='orange')
plt.xlabel('Index') # Using index as x-axis
plt.ylabel('Measurements (cm)')
plt.title('Sepal Length and Width over Samples')
plt.legend()
plt.show()

#Bar chart showing the comparison of a numerical value across categories (e.g., average petal length per species).
plt.figure(figsize=(8, 6))
sns.barplot(x='class', y='petal length', data=iris_data, ci=None)
plt.title('Average Petal Length per class')
plt.xlabel('class')   
plt.ylabel('Average Petal Length (cm)')
plt.show()

#Histogram of a numerical column to understand its distribution.
plt.figure(figsize=(8, 6))
sns.histplot(iris_data['sepal length'], bins=20, kde=True)
plt.title('Distribution of Sepal Length')
plt.xlabel('Sepal Length (cm)')
plt.ylabel('Frequency')
plt.show()

#Scatter plot to visualize the relationship between two numerical columns (e.g., sepal length vs. petal length).
plt.figure(figsize=(8, 6))
sns.scatterplot(x='sepal length', y='petal length', hue='class', data=iris_data)
plt.title('Sepal Length vs. Petal Length')
plt.xlabel('Sepal Length (cm)')
plt.ylabel('Petal Length (cm)')
plt.legend(title='class')
plt.show()

#