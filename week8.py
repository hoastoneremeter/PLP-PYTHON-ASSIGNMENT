import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os
import streamlit

# Corrected function to read a CSV file into a pandas DataFrame
df = pd.read_csv('metadata.csv')
print(df)

# Display the first few rows of the DataFrame
print(df.head(10))

#Check the DataFrame dimensions (rows, columns)
print(df.shape)
print(df.columns)

#Identify data types of each column
print(df.dtypes)

#Check for missing values in important columns
print(df.isnull().sum())
 
 #Generate basic statistics for numerical columns
print(df.describe())

#Identify columns with many missing values
missing_threshold = 0.5
missing_data = df.isnull().mean()
columns_to_drop = missing_data[missing_data > missing_threshold].index
print("Columns to drop due to missing values:", columns_to_drop.tolist())

#Decide how to handle missing values (dropping)
df_cleaned = df.drop(columns=columns_to_drop)
print("DataFrame shape after dropping columns:", df_cleaned.shape)

#Create a cleaned version of the dataset
print(df_cleaned.head())

#Convert date columns to datetime format
if 'date_column' in df_cleaned.columns:
    df_cleaned['date_column'] = pd.to_datetime(df_cleaned['date_column'], errors='coerce')
    print(df_cleaned['date_column'].head())
  
#Extract year from publication date for time-based analysis
if 'date_column' in df_cleaned.columns:
    df_cleaned['publication_year'] = df_cleaned['date_column'].dt.year
    print(df_cleaned['publication_year'].head())

#Create new columns if needed (e.g., abstract word count)
if 'abstract' in df_cleaned.columns:
    df_cleaned['abstract_word_count'] = df_cleaned['abstract'].apply(lambda x: len(str(x).split()))
    print(df_cleaned[['abstract', 'abstract_word_count']].head())

#Count papers by publication year
if 'publication_year' in df_cleaned.columns:
    papers_per_year = df_cleaned['publication_year'].value_counts().sort_index()
    print(papers_per_year)
  
#Identify top journals publishing COVID-19 research
if 'journal' in df_cleaned.columns:
    top_journals = df_cleaned['journal'].value_counts().head(10)
    print(top_journals)

#Find most frequent words in titles (using simple word frequency)
if 'title' in df_cleaned.columns:
    from collections import Counter
    all_words = ' '.join(df_cleaned['title'].dropna()).lower().split()
    word_counts = Counter(all_words)
    common_words = word_counts.most_common(10)
    print("Most common words in titles:", common_words)

#Plot number of publications over time
if 'publication_year' in df_cleaned.columns:
    plt.figure(figsize=(10, 6))
    sns.lineplot(x=papers_per_year.index, y=papers_per_year.values)
    plt.title('Number of Publications Over Time')
    plt.xlabel('Year')
    plt.ylabel('Number of Publications')
    plt.show()
  
#Create a bar chart of top publishing journals
if 'journal' in df_cleaned.columns:
    top_journals = df_cleaned['journal'].value_counts().head(10)
    plt.figure(figsize=(10, 6))
    sns.barplot(x=top_journals.values, y=top_journals.index, palette='viridis')
    plt.title('Top 10 Publishing Journals')
    plt.xlabel('Number of Publications')
    plt.ylabel('Journal')
    plt.show()
    
#Generate a word cloud of paper titles
if 'title' in df_cleaned.columns:
    from wordcloud import WordCloud
    title_text = ' '.join(df_cleaned['title'].dropna())
    wordcloud = WordCloud(width=800, height=400, background_color='white').generate(title_text)
    plt.figure(figsize=(10, 6))
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis('off')
    plt.title('Word Cloud of Paper Titles')
    plt.show()
    
#Plot distribution of paper counts by source
if 'source' in df_cleaned.columns:
    plt.figure(figsize=(10, 6))
    sns.countplot(y='source', data=df_cleaned, order=df_cleaned['source'].value_counts().index, palette='magma')
    plt.title('Distribution of Paper Counts by Source')
    plt.xlabel('Number of Papers')
    plt.ylabel('Source')
    plt.show()

#Create a basic layout with title and description
streamlit.title("COVID-19 Research Paper Analysis")
streamlit.write("""This dashboard presents an analysis of COVID-19 research papers, including trends over time, top journals, and common keywords in titles.""")

#Add interactive widgets (sliders, dropdowns)
year_filter = streamlit.slider("Select Publication Year", int(df_cleaned['publication_year'].min()), int(df_cleaned['publication_year'].max()), (2020, 2023))
filtered_data = df_cleaned[(df_cleaned['publication_year'] >= year_filter[0]) & (df_cleaned['publication_year'] <= year_filter[1])]
streamlit.write(f"Displaying data for years: {year_filter[0]} to {year_filter[1]}")
streamlit.dataframe(filtered_data)  

#Display your visualizations in the app
streamlit.pyplot(plt)

#Show a sample of the data
streamlit.subheader("Sample Data")
streamlit.dataframe(df_cleaned.head(10))
