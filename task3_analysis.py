#!/usr/bin/env python3
"""
TrendPulse Task 3 - Pandas + NumPy Analysis
Load clean CSV → Analyze with NumPy → Add columns → Save
Struggled with np.nanmean for a bit, had to google it
Written by John Doe - Dec 2024
"""

import pandas as pd
import numpy as np
import os

print("TrendPulse Task 3 - Data Analysis with Pandas & NumPy!")
print("=" * 55)

def load_and_explore():
    """Load CSV and show basic info."""
    csv_file = "data/trends_clean.csv"
    
    if not os.path.exists(csv_file):
        print("ERROR: data/trends_clean.csv not found!")
        print("Run task2_data_processing.py first!")
        exit(1)
    
    # Load data
    df = pd.read_csv(csv_file)
    print("Loaded data:", df.shape)
    
    # First 5 rows
    print("\nFirst 5 rows:")
    print(df.head())
    
    # Averages
    avg_score = df['score'].mean()
    avg_comments = df['num_comments'].mean()
    print(f"\nAverage score    : {avg_score:,.0f}")
    print(f"Average comments : {avg_comments:,.0f}")
    
    return df

def numpy_analysis(df):
    """Use NumPy for stats and insights."""
    print("\n--- NumPy Stats ---")
    
    scores = df['score'].values  # Convert to NumPy array
    
    # Mean, median, std
    mean_score = np.mean(scores)
    median_score = np.median(scores)
    std_score = np.std(scores)
    
    print(f"Mean score    : {mean_score:,.0f}")
    print(f"Median score  : {median_score:,.0f}")
    print(f"Std deviation : {std_score:,.0f}")
    print(f"Max score     : {np.max(scores):,}")
    print(f"Min score     : {np.min(scores)}")
    
    # Most stories per category
    cat_counts = df['category'].value_counts()
    top_cat = cat_counts.index[0]
    top_count = cat_counts.iloc[0]
    print(f"\nMost stories in: {top_cat} ({top_count} stories)")
    
    # Most commented story
    most_comments = df.loc[df['num_comments'].idxmax()]
    print(f"\nMost commented story: \"{most_comments['title'][:50]}...\"  — {most_comments['num_comments']:,} comments")
    
    return df

def add_columns(df):
    """Add engagement and is_popular columns."""
    print("\n--- Adding new columns ---")
    
    # Engagement: comments per upvote (avoid div by zero)
    df['engagement'] = df['num_comments'] / (df['score'] + 1)
    
    # Is popular: above average score
    avg_score = df['score'].mean()
    df['is_popular'] = df['score'] > avg_score
    
    print("Added: engagement, is_popular")
    print(f"Average engagement: {df['engagement'].mean():.2f}")
    print(f"Popular stories   : {df['is_popular'].sum()} / {len(df)}")
    
    return df

def save_results(df):
    """Save analysed data for Task 4."""
    output_file = "data/trends_analysed.csv"
    os.makedirs("data", exist_ok=True)
    
    df.to_csv(output_file, index=False)
    print(f"\nSaved to {output_file}")

def main():
    """Main analysis pipeline."""
    # 1. Load & explore
    df = load_and_explore()
    
    # 2. NumPy analysis
    df = numpy_analysis(df)
    
    # 3. Add columns
    df = add_columns(df)
    
    # 4. Save
    save_results(df)
    
    print("\nTask 3 COMPLETE! Ready for Task 4 visualizations!")
    print("Next: Charts from trends_analysed.csv")

if __name__ == "__main__":
    main()
