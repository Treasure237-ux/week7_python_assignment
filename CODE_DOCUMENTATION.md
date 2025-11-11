# Code Documentation: Week 7 Python Assignment

## Table of Contents
1. [Script Overview](#script-overview)
2. [Task 1: Load and Explore](#task-1-load-and-explore)
3. [Task 2: Basic Data Analysis](#task-2-basic-data-analysis)
4. [Task 3: Data Visualization](#task-3-data-visualization)
5. [Error Handling](#error-handling)
6. [Running the Script](#running-the-script)

---

## Script Overview

The main script `data_analysis.py` is organized into three major sections corresponding to the three tasks. Each section contains:
- Input/data processing
- Analysis/computation
- Output/visualization
- Error handling

**Key Libraries:**
```python
import pandas as pd          # Data manipulation
import numpy as np           # Numerical computing
import matplotlib.pyplot as plt  # Basic plotting
import seaborn as sns        # Advanced visualization
from sklearn.datasets import load_iris  # Dataset source
```

---

## Task 1: Load and Explore

### 1.1 Dataset Loading

```python
iris_data = load_iris()
df = pd.DataFrame(data=iris_data.data, columns=iris_data.feature_names)
df['species'] = iris_data.target_names[iris_data.target]
```

**What it does:**
- Loads the Iris dataset from scikit-learn
- Creates a pandas DataFrame with 4 feature columns
- Adds a 'species' column with human-readable species names

**Why this approach:**
- `load_iris()` provides clean, pre-processed data
- Converting to DataFrame enables pandas operations
- Adding species names improves readability

### 1.2 Dataset Inspection

```python
print(df.head(10))          # Display first 10 rows
print(df.dtypes)            # Show data types
df.info()                   # Detailed information
```

**Output includes:**
- First 10 sample rows for manual inspection
- Data types (float64 for measurements, object for species)
- Memory usage and column information

### 1.3 Missing Value Detection

```python
missing_values = df.isnull().sum()
print(missing_values)

if missing_values.sum() == 0:
    print("✓ No missing values found!")
else:
    df = df.dropna()        # Remove rows with missing values
```

**Logic:**
- Checks each column for null values
- If any found: drops those rows
- If none found: dataset is clean and ready

### 1.4 Data Summary

```python
print(f"Total records: {len(df)}")
print(f"Unique species: {df['species'].nunique()}")
print(df['species'].value_counts())
```

**Results:**
- 150 total records
- 3 unique species
- 50 records per species (balanced dataset)

---

## Task 2: Basic Data Analysis

### 2.1 Descriptive Statistics

```python
print(df.describe())
```

**Provides:**
- Count (non-null values)
- Mean (average)
- Std (standard deviation)
- Min/Max (range)
- 25%, 50%, 75% percentiles (quartiles)

**Interpretation:**
```
sepal length (cm):
  - Mean: 5.84 cm (average value)
  - Std: 0.83 cm (variation from mean)
  - Range: 4.3 to 7.9 cm (min to max)
  - 50% of values between 5.1 and 6.4 cm (IQR)
```

### 2.2 Additional Statistics

```python
median_values = df.select_dtypes(include=[np.number]).median()
mode_values = df.select_dtypes(include=[np.number]).mode().iloc[0]
```

**Why these matter:**
- **Median**: Less affected by outliers than mean
- **Mode**: Most frequently occurring value
- Together: provide robust statistical picture

### 2.3 Grouping Analysis

```python
grouped_stats = df.groupby('species')[numerical_cols].mean()
print(grouped_stats)
```

**Process:**
1. Groups data by species (3 groups)
2. Calculates mean for each numerical column
3. Displays results as a table

**Results show:**
```
              sepal length  sepal width  petal length  petal width
setosa              5.01        3.43        1.46         0.25
versicolor          5.94        2.77        4.26         1.33
virginica           6.59        2.97        5.55         2.03
```

**Key insights:**
- Petal length is most different between species (1.46 vs 5.55)
- Setosa is distinctly smaller
- Virginica is distinctly larger

### 2.4 Correlation Analysis

```python
correlation_matrix = df.select_dtypes(include=[np.number]).corr()
print(correlation_matrix)
```

**Correlation Interpretation:**
- Values range from -1 to +1
- Close to +1: strong positive relationship
- Close to -1: strong negative relationship
- Close to 0: no relationship

**Key findings:**
```
Petal Length ↔ Petal Width: 0.963 (VERY strong)
  → Longer petals tend to be wider

Sepal Length ↔ Petal Length: 0.872 (STRONG)
  → Larger sepals associated with larger petals

Sepal Width ↔ Petal Length: -0.428 (MODERATE negative)
  → Wider sepals associated with shorter petals
```

### 2.5 Pattern Identification

```python
print(f"Highest avg sepal length: {grouped_stats['sepal length (cm)'].idxmax()}")
print(f"Lowest avg sepal length: {grouped_stats['sepal length (cm)'].idxmin()}")
```

**Patterns extracted:**
- Species clustering (each species has distinct characteristics)
- Feature relationships (some features move together)
- Variation levels (petal features vary more than sepal features)

---

## Task 3: Data Visualization

### 3.1 Visualization 1: Line Chart

```python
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
```

**What it does:**
- Sorts data by sepal length
- Plots line for each species
- Shows trend/pattern over samples

**Parameters:**
- `marker='o'`: Circular markers at each point
- `linewidth=2`: Thickness of line
- `alpha=0.7`: Transparency (70% opaque)

### 3.2 Visualization 2: Bar Chart

```python
ax2 = plt.subplot(2, 2, 2)
species_avg_petal = df.groupby('species')['petal length (cm)'].mean()
colors = ['#FF6B6B', '#4ECDC4', '#45B7D1']
bars = ax2.bar(species_avg_petal.index, species_avg_petal.values, 
               color=colors, alpha=0.8, edgecolor='black', linewidth=1.5)

# Add value labels on bars
for bar in bars:
    height = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2., height,
            f'{height:.2f}', ha='center', va='bottom', fontweight='bold')
```

**What it does:**
- Groups by species and calculates mean petal length
- Creates bars with custom colors
- Adds value labels on top of each bar

**Customization:**
- `edgecolor='black'`: Outline around bars
- `ha='center'`: Horizontal alignment for labels
- `va='bottom'`: Vertical alignment (label above bar)

### 3.3 Visualization 3: Histogram

```python
ax3 = plt.subplot(2, 2, 3)
ax3.hist(df['sepal length (cm)'], bins=20, color='#95E1D3', 
        edgecolor='black', alpha=0.7, linewidth=1.5)

mean_val = df['sepal length (cm)'].mean()
median_val = df['sepal length (cm)'].median()

ax3.axvline(mean_val, color='red', linestyle='--', linewidth=2.5, 
           label=f'Mean: {mean_val:.2f}')
ax3.axvline(median_val, color='green', linestyle='--', linewidth=2.5, 
           label=f'Median: {median_val:.2f}')
```

**What it does:**
- Creates histogram with 20 bins
- Overlays vertical lines for mean and median
- Shows distribution shape and centrality

**Parameters:**
- `bins=20`: Number of histogram bars
- `linestyle='--'`: Dashed lines for mean/median
- Color coding: Red for mean, green for median

### 3.4 Visualization 4: Scatter Plot

```python
ax4 = plt.subplot(2, 2, 4)
color_map = {'setosa': '#FF6B6B', 'versicolor': '#4ECDC4', 'virginica': '#45B7D1'}

for species in df['species'].unique():
    species_data = df[df['species'] == species]
    ax4.scatter(species_data['sepal length (cm)'], 
               species_data['petal length (cm)'],
               label=species, s=100, alpha=0.7, 
               edgecolors='black', linewidth=1,
               color=color_map[species])
```

**What it does:**
- Plots one point for each flower
- X-axis: sepal length, Y-axis: petal length
- Colors represent species
- Shows relationship between variables

**Parameters:**
- `s=100`: Size of points
- `edgecolors='black'`: Outline color
- `linewidth=1`: Outline thickness

### 3.5 Additional Visualizations

**Correlation Heatmap:**
```python
correlation = numeric_df.corr()
sns.heatmap(correlation, annot=True, fmt='.2f', cmap='coolwarm', 
           center=0, square=True, linewidths=1, cbar_kws={"shrink": 0.8})
```
- Shows correlation matrix as color grid
- Red = positive correlation
- Blue = negative correlation
- Numbers show exact values

**Species Distribution Pie Chart:**
```python
species_counts = df['species'].value_counts()
ax6.pie(species_counts.values, labels=species_counts.index, 
       autopct='%1.1f%%', colors=colors_pie, explode=(0.05, 0.05, 0.05))
```
- Shows proportion of each species
- Exploded slices for emphasis
- Percentage labels for clarity

### 3.6 Plot Customization Best Practices

```python
# Titles and Labels
ax.set_title('Chart Title', fontsize=12, fontweight='bold')
ax.set_xlabel('X-axis Label', fontsize=11, fontweight='bold')
ax.set_ylabel('Y-axis Label', fontsize=11, fontweight='bold')

# Legend
ax.legend(title='Legend Title', fontsize=10)

# Grid
ax.grid(True, alpha=0.3)

# Layout
plt.tight_layout()

# Saving
plt.savefig('filename.png', dpi=300, bbox_inches='tight')
```

**Why these matter:**
- `fontsize` and `fontweight`: Readability
- `alpha`: Visual clarity and overlap handling
- `dpi=300`: High resolution for professional use
- `bbox_inches='tight'`: No extra whitespace

---

## Error Handling

### 3.1 Data Loading Errors

```python
try:
    iris_data = load_iris()
    df = pd.DataFrame(data=iris_data.data, columns=iris_data.feature_names)
except FileNotFoundError as e:
    print(f"✗ Error: Dataset file not found - {e}")
except Exception as e:
    print(f"✗ Error loading dataset: {e}")
    exit(1)
```

**Handles:**
- Missing dataset files
- Unexpected errors during loading
- Exits program if critical error occurs

### 3.2 Data Analysis Errors

```python
try:
    print(df.describe())
    grouped_stats = df.groupby('species')[numerical_cols].mean()
except Exception as e:
    print(f"✗ Error during data analysis: {e}")
```

**Handles:**
- Missing columns
- Type mismatches
- Invalid grouping operations

### 3.3 Visualization Errors

```python
try:
    plt.tight_layout()
    plt.savefig('filename.png', dpi=300, bbox_inches='tight')
    plt.show()
except Exception as e:
    print(f"✗ Error during visualization: {e}")
    import traceback
    traceback.print_exc()
```

**Handles:**
- File I/O errors
- Display errors
- Provides full traceback for debugging

---

## Running the Script

### Step 1: Install Dependencies
```bash
pip install pandas numpy matplotlib seaborn scikit-learn
```

### Step 2: Navigate to Directory
```bash
cd "c:\Users\USER\OneDrive\Desktop\python session\week7_python_assignment"
```

### Step 3: Run Script
```bash
python data_analysis.py
```

### Step 4: View Output
- Console output appears in terminal
- Three PNG files are generated:
  - `data_analysis_visualizations.png`
  - `correlation_heatmap.png`
  - `species_distribution.png`

---

## Code Quality Features

### Documentation
- Clear section headers
- Inline comments explaining logic
- Docstring at top of file
- Descriptive variable names

### Organization
- Logical grouping by task
- Consistent formatting
- Error handling throughout
- Clear output messages

### Best Practices
- Using with statements (where applicable)
- Avoiding hardcoded values
- Proper variable naming conventions
- DRY principle (Don't Repeat Yourself)

### Performance Considerations
- Efficient pandas operations
- Vectorized calculations where possible
- Minimal redundant computations
- Reasonable visualization size

---

## Troubleshooting

**Problem: Script hangs when displaying plots**
- Solution: Close plot windows to continue execution

**Problem: Missing module error**
- Solution: Install missing package with `pip install package_name`

**Problem: File not found error**
- Solution: Ensure you're in the correct directory and files exist

**Problem: Plots look unclear**
- Solution: Increase DPI or figure size
- Edit: Change `dpi=300` or `figsize=(16, 12)`

---

## Extension Ideas

Future enhancements could include:
1. Interactive plots using Plotly
2. Machine learning classification models
3. Cross-validation and model evaluation
4. Advanced statistical tests (ANOVA, t-tests)
5. 3D visualization of feature space
6. Dimensionality reduction (PCA, t-SNE)
7. Clustering analysis (K-means, hierarchical)
8. Web dashboard using Flask/Streamlit

---

**End of Code Documentation**
