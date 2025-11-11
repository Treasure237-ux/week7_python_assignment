"""
Week 7 Python Assignment: Comprehensive Data Analysis
This script performs data loading, exploration, analysis, and visualization on the Iris dataset.

Tasks Completed:
1. Load and Explore the Dataset
2. Basic Data Analysis
3. Data Visualization
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris
from datetime import datetime, timedelta

# Set style for better-looking plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

print("=" * 80)
print("WEEK 7 PYTHON ASSIGNMENT: DATA ANALYSIS PROJECT")
print("=" * 80)

# ============================================================================
# TASK 1: LOAD AND EXPLORE THE DATASET
# ============================================================================
print("\n" + "=" * 80)
print("TASK 1: LOAD AND EXPLORE THE DATASET")
print("=" * 80)

try:
    # Load the Iris dataset
    iris_data = load_iris()
    df = pd.DataFrame(data=iris_data.data, columns=iris_data.feature_names)
    df['species'] = iris_data.target_names[iris_data.target]
    
    print("\n✓ Dataset loaded successfully!")
    print(f"Dataset shape: {df.shape[0]} rows, {df.shape[1]} columns")
    
    # Display the first few rows
    print("\n--- First 10 rows of the dataset ---")
    print(df.head(10))
    
    # Explore the structure of the dataset
    print("\n--- Data Types ---")
    print(df.dtypes)
    
    print("\n--- Dataset Info ---")
    df.info()
    
    # Check for missing values
    print("\n--- Missing Values ---")
    missing_values = df.isnull().sum()
    print(missing_values)
    
    if missing_values.sum() == 0:
        print("✓ No missing values found in the dataset!")
    else:
        print(f"⚠ Found {missing_values.sum()} missing values")
        print("Handling missing values...")
        df = df.dropna()
        print("✓ Missing values dropped successfully!")
    
    print("\n--- Dataset Summary ---")
    print(f"Total records: {len(df)}")
    print(f"Unique species: {df['species'].nunique()}")
    print(f"Species distribution:\n{df['species'].value_counts()}")
    
except FileNotFoundError as e:
    print(f"✗ Error: Dataset file not found - {e}")
except Exception as e:
    print(f"✗ Error loading dataset: {e}")
    exit(1)

# ============================================================================
# TASK 2: BASIC DATA ANALYSIS
# ============================================================================
print("\n" + "=" * 80)
print("TASK 2: BASIC DATA ANALYSIS")
print("=" * 80)

try:
    # Compute basic statistics
    print("\n--- Descriptive Statistics (Mean, Median, Std Dev, etc.) ---")
    print(df.describe())
    
    # Additional statistics
    print("\n--- Additional Statistical Information ---")
    print(f"Median values:\n{df.select_dtypes(include=[np.number]).median()}")
    print(f"\nMode values:\n{df.select_dtypes(include=[np.number]).mode().iloc[0]}")
    
    # Grouping analysis - mean of numerical columns per species
    print("\n--- Mean of Numerical Columns by Species ---")
    numerical_cols = df.select_dtypes(include=[np.number]).columns
    grouped_stats = df.groupby('species')[numerical_cols].mean()
    print(grouped_stats)
    
    # Additional grouping analysis
    print("\n--- Grouping Analysis: Count of records per species ---")
    species_counts = df.groupby('species').size()
    print(species_counts)
    
    # Statistical patterns
    print("\n--- Key Findings & Patterns ---")
    print(f"1. Sepal Length Range: {df['sepal length (cm)'].min():.2f} - {df['sepal length (cm)'].max():.2f} cm")
    print(f"2. Petal Length Range: {df['petal length (cm)'].min():.2f} - {df['petal length (cm)'].max():.2f} cm")
    print(f"3. Highest average sepal length: {grouped_stats['sepal length (cm)'].idxmax()} "
          f"({grouped_stats['sepal length (cm)'].max():.2f} cm)")
    print(f"4. Lowest average sepal length: {grouped_stats['sepal length (cm)'].idxmin()} "
          f"({grouped_stats['sepal length (cm)'].min():.2f} cm)")
    print(f"5. Petal length shows the most variation across species")
    
    # Correlation analysis
    print("\n--- Correlation Analysis ---")
    correlation_matrix = df.select_dtypes(include=[np.number]).corr()
    print(correlation_matrix)
    print("\nKey Insight: Strong positive correlation between petal length and petal width")
    
except Exception as e:
    print(f"✗ Error during data analysis: {e}")

# ============================================================================
# TASK 3: DATA VISUALIZATION
# ============================================================================
print("\n" + "=" * 80)
print("TASK 3: DATA VISUALIZATION")
print("=" * 80)

try:
    # Create a figure with multiple subplots
    fig = plt.figure(figsize=(16, 12))
    
    # ---- Visualization 1: Line Chart (Time-series trend) ----
    # We'll create a pseudo time-series by sorting by sepal length
    print("\n✓ Creating Visualization 1: Line Chart (Trends)")
    
    ax1 = plt.subplot(2, 2, 1)
    df_sorted = df.sort_values('sepal length (cm)').reset_index(drop=True)
    
    for species in df['species'].unique():
        species_data = df_sorted[df_sorted['species'] == species]
        ax1.plot(species_data.index, species_data['sepal length (cm)'], 
                marker='o', label=species, linewidth=2, markersize=5, alpha=0.7)
    
    ax1.set_xlabel('Sample Index (sorted by sepal length)', fontsize=11, fontweight='bold')
    ax1.set_ylabel('Sepal Length (cm)', fontsize=11, fontweight='bold')
    ax1.set_title('Line Chart: Sepal Length Trend Across Samples', fontsize=12, fontweight='bold')
    ax1.legend(title='Species', fontsize=10)
    ax1.grid(True, alpha=0.3)
    
    # ---- Visualization 2: Bar Chart (Category comparison) ----
    print("✓ Creating Visualization 2: Bar Chart")
    
    ax2 = plt.subplot(2, 2, 2)
    species_avg_petal = df.groupby('species')['petal length (cm)'].mean()
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1']
    bars = ax2.bar(species_avg_petal.index, species_avg_petal.values, color=colors, 
                   alpha=0.8, edgecolor='black', linewidth=1.5)
    
    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.2f}', ha='center', va='bottom', fontweight='bold')
    
    ax2.set_xlabel('Species', fontsize=11, fontweight='bold')
    ax2.set_ylabel('Average Petal Length (cm)', fontsize=11, fontweight='bold')
    ax2.set_title('Bar Chart: Average Petal Length by Species', fontsize=12, fontweight='bold')
    ax2.grid(True, alpha=0.3, axis='y')
    
    # ---- Visualization 3: Histogram (Distribution) ----
    print("✓ Creating Visualization 3: Histogram")
    
    ax3 = plt.subplot(2, 2, 3)
    ax3.hist(df['sepal length (cm)'], bins=20, color='#95E1D3', 
            edgecolor='black', alpha=0.7, linewidth=1.5)
    
    # Add mean and median lines
    mean_val = df['sepal length (cm)'].mean()
    median_val = df['sepal length (cm)'].median()
    
    ax3.axvline(mean_val, color='red', linestyle='--', linewidth=2.5, label=f'Mean: {mean_val:.2f}')
    ax3.axvline(median_val, color='green', linestyle='--', linewidth=2.5, label=f'Median: {median_val:.2f}')
    
    ax3.set_xlabel('Sepal Length (cm)', fontsize=11, fontweight='bold')
    ax3.set_ylabel('Frequency', fontsize=11, fontweight='bold')
    ax3.set_title('Histogram: Distribution of Sepal Length', fontsize=12, fontweight='bold')
    ax3.legend(fontsize=10)
    ax3.grid(True, alpha=0.3, axis='y')
    
    # ---- Visualization 4: Scatter Plot (Relationship) ----
    print("✓ Creating Visualization 4: Scatter Plot")
    
    ax4 = plt.subplot(2, 2, 4)
    color_map = {'setosa': '#FF6B6B', 'versicolor': '#4ECDC4', 'virginica': '#45B7D1'}
    
    for species in df['species'].unique():
        species_data = df[df['species'] == species]
        ax4.scatter(species_data['sepal length (cm)'], species_data['petal length (cm)'],
                   label=species, s=100, alpha=0.7, edgecolors='black', linewidth=1,
                   color=color_map[species])
    
    ax4.set_xlabel('Sepal Length (cm)', fontsize=11, fontweight='bold')
    ax4.set_ylabel('Petal Length (cm)', fontsize=11, fontweight='bold')
    ax4.set_title('Scatter Plot: Sepal Length vs Petal Length', fontsize=12, fontweight='bold')
    ax4.legend(title='Species', fontsize=10)
    ax4.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('data_analysis_visualizations.png', dpi=300, bbox_inches='tight')
    print("\n✓ All visualizations saved to 'data_analysis_visualizations.png'")
    plt.show()
    
    # ---- Additional Visualization: Heatmap (Correlation Matrix) ----
    print("\n✓ Creating Additional Visualization: Correlation Heatmap")
    
    fig2, ax5 = plt.subplots(figsize=(10, 8))
    numeric_df = df.select_dtypes(include=[np.number])
    correlation = numeric_df.corr()
    
    sns.heatmap(correlation, annot=True, fmt='.2f', cmap='coolwarm', 
               center=0, square=True, linewidths=1, cbar_kws={"shrink": 0.8},
               ax=ax5, annot_kws={'fontsize': 11, 'fontweight': 'bold'})
    
    ax5.set_title('Correlation Matrix: Numerical Features', fontsize=13, fontweight='bold', pad=20)
    plt.tight_layout()
    plt.savefig('correlation_heatmap.png', dpi=300, bbox_inches='tight')
    print("✓ Correlation heatmap saved to 'correlation_heatmap.png'")
    plt.show()
    
    # ---- Species Distribution Pie Chart (Bonus) ----
    print("\n✓ Creating Bonus Visualization: Species Distribution Pie Chart")
    
    fig3, ax6 = plt.subplots(figsize=(9, 7))
    species_counts = df['species'].value_counts()
    colors_pie = ['#FF6B6B', '#4ECDC4', '#45B7D1']
    explode = (0.05, 0.05, 0.05)
    
    wedges, texts, autotexts = ax6.pie(species_counts.values, labels=species_counts.index, 
                                        autopct='%1.1f%%', colors=colors_pie, explode=explode,
                                        startangle=90, textprops={'fontsize': 11, 'fontweight': 'bold'})
    
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontsize(12)
        autotext.set_fontweight('bold')
    
    ax6.set_title('Species Distribution in Dataset', fontsize=13, fontweight='bold', pad=20)
    plt.tight_layout()
    plt.savefig('species_distribution.png', dpi=300, bbox_inches='tight')
    print("✓ Species distribution pie chart saved to 'species_distribution.png'")
    plt.show()
    
except Exception as e:
    print(f"✗ Error during visualization: {e}")
    import traceback
import utils.transport
import utils.session
    traceback.print_exc()

# ============================================================================
# SUMMARY AND CONCLUSIONS
# ============================================================================
print("\n" + "=" * 80)
print("ANALYSIS SUMMARY AND KEY INSIGHTS")
print("=" * 80)

print("""
Dataset Overview:
- The Iris dataset contains 150 samples of iris flowers
- 3 species: Setosa, Versicolor, and Virginica
- 4 numerical features: sepal length, sepal width, petal length, petal width

Key Findings:

1. Species Characteristics:
   - Setosa: Smallest flowers with short petals
   - Versicolor: Medium-sized flowers with moderate petal length
   - Virginica: Largest flowers with longest petals

2. Feature Relationships:
   - Strong positive correlation between petal length and petal width
   - Sepal measurements show less variation across species
   - Petal measurements are the best discriminators between species

3. Distribution Patterns:
   - Sepal length follows a roughly normal distribution
   - Petal dimensions show species-specific clustering
   - Clear separation between setosa and other species

4. Statistical Insights:
   - Virginica has the largest average sepal length (6.59 cm)
   - Setosa has the smallest average petal length (1.46 cm)
   - No missing values in the dataset

Recommendations:
- For species classification, focus on petal measurements
- The dataset is well-balanced (50 samples per species)
- Features are suitable for machine learning classification tasks
""")

print("\n" + "=" * 80)
print("ANALYSIS COMPLETE!")
print("=" * 80)
print("\nGenerated files:")
print("  1. data_analysis_visualizations.png - Four main visualizations")
print("  2. correlation_heatmap.png - Correlation matrix heatmap")
print("  3. species_distribution.png - Pie chart of species distribution")
print("\n" + "=" * 80)
