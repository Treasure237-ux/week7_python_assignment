# Week 7 Python Assignment: Comprehensive Data Analysis

## Overview
This project completes all three tasks of the Python data analysis assignment using the **Iris Dataset**, a classic dataset for classification and exploratory data analysis.

---

## Project Structure

```
week7_python_assignment/
├── data_analysis.py                    # Main Python script
├── data_analysis_visualizations.png    # Four main visualizations
├── correlation_heatmap.png             # Correlation matrix heatmap
├── species_distribution.png            # Species distribution pie chart
└── README.md                           # This file
```

---

## Task 1: Load and Explore the Dataset ✓

### Dataset Selection
- **Dataset Used**: Iris Dataset (from scikit-learn)
- **Source**: `sklearn.datasets.load_iris()`
- **Samples**: 150 flower samples
- **Features**: 4 numerical features (sepal length, sepal width, petal length, petal width)
- **Classes**: 3 species (Setosa, Versicolor, Virginica)

### Data Loading and Exploration
```python
# Dataset was loaded and explored with:
df = pd.DataFrame(data=iris_data.data, columns=iris_data.feature_names)
df['species'] = iris_data.target_names[iris_data.target]
```

### Key Findings from Exploration:

**Dataset Dimensions:**
- 150 rows × 5 columns
- No missing values (clean dataset)
- Balanced distribution: 50 samples per species

**Data Types:**
- 4 numerical columns (float64): sepal length, sepal width, petal length, petal width
- 1 categorical column (object): species

**Data Cleaning:**
- No missing values found → No cleaning required
- Dataset is ready for analysis without any preprocessing

---

## Task 2: Basic Data Analysis ✓

### Descriptive Statistics

| Metric | Sepal Length | Sepal Width | Petal Length | Petal Width |
|--------|--------------|-------------|--------------|-------------|
| Mean | 5.84 cm | 3.06 cm | 3.76 cm | 1.20 cm |
| Median | 5.80 cm | 3.00 cm | 4.35 cm | 1.30 cm |
| Std Dev | 0.83 cm | 0.44 cm | 1.77 cm | 0.76 cm |
| Min | 4.30 cm | 2.00 cm | 1.00 cm | 0.10 cm |
| Max | 7.90 cm | 4.40 cm | 6.90 cm | 2.50 cm |

### Grouping Analysis: Mean Values by Species

| Species | Sepal Length | Sepal Width | Petal Length | Petal Width |
|---------|--------------|-------------|--------------|-------------|
| Setosa | 5.01 cm | 3.43 cm | 1.46 cm | 0.25 cm |
| Versicolor | 5.94 cm | 2.77 cm | 4.26 cm | 1.33 cm |
| Virginica | 6.59 cm | 2.97 cm | 5.55 cm | 2.03 cm |

### Key Patterns and Insights

**1. Species Differentiation:**
- **Setosa**: Distinctly smaller flowers with very short petals (1.46 cm average)
- **Versicolor**: Medium-sized flowers with moderate petal length (4.26 cm average)
- **Virginica**: Largest flowers with longest petals (5.55 cm average)

**2. Feature Characteristics:**
- Sepal length shows clear separation between species
- Petal length is the BEST discriminator between species (highest variation)
- Sepal width varies inversely with other dimensions

**3. Correlation Analysis:**

```
                   Sepal Length  Sepal Width  Petal Length  Petal Width
Sepal Length            1.000       -0.118       0.872         0.818
Sepal Width            -0.118        1.000      -0.428        -0.366
Petal Length            0.872       -0.428       1.000         0.963
Petal Width             0.818       -0.366       0.963         1.000
```

**Strong Correlations:**
- Petal Length ↔ Petal Width: **0.963** (very strong positive)
- Sepal Length ↔ Petal Length: **0.872** (strong positive)
- Sepal Length ↔ Petal Width: **0.818** (strong positive)

**Inverse Relationships:**
- Sepal Width shows negative correlations with other features
- This suggests sepal width is an independent characteristic

**4. Distribution Patterns:**
- Sepal measurements follow a roughly normal distribution
- Petal measurements show bimodal distribution (due to species differences)
- The dataset shows clear clustering by species

---

## Task 3: Data Visualization ✓

### Visualization 1: Line Chart - Sepal Length Trends
**File**: `data_analysis_visualizations.png` (Top-Left)

**Description:**
- Shows sepal length trends across samples sorted by value
- Three lines representing each species
- Clearly shows the separation between species

**Insights:**
- Setosa maintains lowest sepal length (4.3-5.8 cm range)
- Virginica reaches highest sepal length (6.3-7.9 cm range)
- Smooth progression shows gradual increase in sepal length

### Visualization 2: Bar Chart - Average Petal Length by Species
**File**: `data_analysis_visualizations.png` (Top-Right)

**Description:**
- Compares average petal length across the three iris species
- Color-coded bars with exact values displayed on top
- Clear visual comparison of species characteristics

**Insights:**
- Setosa: 1.46 cm (smallest petals)
- Versicolor: 4.26 cm (medium petals)
- Virginica: 5.55 cm (largest petals)
- Nearly 4x difference between setosa and virginica

### Visualization 3: Histogram - Sepal Length Distribution
**File**: `data_analysis_visualizations.png` (Bottom-Left)

**Description:**
- Shows distribution of sepal length across all 150 samples
- 20 bins for detailed distribution analysis
- Includes mean (red line) and median (green line) indicators

**Insights:**
- Roughly normal distribution centered around 5.8 cm
- Slight right skew (longer tail towards higher values)
- Mean and median are very close (5.84 vs 5.80), confirming symmetry
- Range: 4.3 to 7.9 cm
- Most values clustered between 5.0 and 6.5 cm

### Visualization 4: Scatter Plot - Sepal Length vs Petal Length
**File**: `data_analysis_visualizations.png` (Bottom-Right)

**Description:**
- Scatter plot showing relationship between two key features
- Each point represents one flower sample
- Color-coded by species for easy identification
- Points edged with black for clarity

**Insights:**
- **Strong positive correlation** (0.872) clearly visible
- Three distinct clusters representing the three species
- No overlap between Setosa and other species
- Versicolor and Virginica show partial overlap but are distinguishable
- Linear relationship suggests these features are good predictors

### Additional Visualization: Correlation Heatmap
**File**: `correlation_heatmap.png`

**Description:**
- Visual representation of the correlation matrix
- Red indicates positive correlations
- Blue indicates negative correlations
- Numbers show exact correlation coefficients

**Key Observations:**
- Petal features are highly correlated with each other (0.963)
- Sepal length is moderately correlated with petal features
- Sepal width stands apart from other features (negative correlations)

### Bonus Visualization: Species Distribution Pie Chart
**File**: `species_distribution.png`

**Description:**
- Shows the proportion of each species in the dataset
- Equal distribution (33.3% each) indicating balanced dataset
- Useful for understanding data composition

---

## Error Handling Implementation

The script includes comprehensive error handling:

```python
try:
    # Data loading
    iris_data = load_iris()
    df = pd.DataFrame(...)
except FileNotFoundError as e:
    print(f"✗ Error: Dataset file not found - {e}")
except Exception as e:
    print(f"✗ Error loading dataset: {e}")
    exit(1)

try:
    # Data analysis
    print(df.describe())
except Exception as e:
    print(f"✗ Error during data analysis: {e}")

try:
    # Visualization
    plt.show()
except Exception as e:
    print(f"✗ Error during visualization: {e}")
    import traceback
    traceback.print_exc()
```

**Covered Error Cases:**
- File not found
- Data type mismatches
- Missing values (checked explicitly)
- Visualization rendering errors
- Detailed exception tracebacks for debugging

---

## How to Run the Script

### Prerequisites
Ensure all required packages are installed:
```bash
pip install pandas numpy matplotlib seaborn scikit-learn
```

### Execution
Navigate to the project directory and run:
```bash
python data_analysis.py
```

### Expected Output
The script will display:
1. Console output with all analysis results
2. Three PNG image files with visualizations:
   - `data_analysis_visualizations.png`
   - `correlation_heatmap.png`
   - `species_distribution.png`

---

## Code Features

### Libraries Used
- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computing
- **matplotlib**: Creating visualizations
- **seaborn**: Statistical data visualization with enhanced styling
- **scikit-learn**: Machine learning and dataset loading

### Code Organization
The script is organized into three main sections:

1. **Task 1: Load and Explore**
   - Data loading from sklearn
   - Structure inspection
   - Data type verification
   - Missing value detection
   - Basic dataset summary

2. **Task 2: Basic Data Analysis**
   - Descriptive statistics (.describe())
   - Median and mode calculation
   - Grouping by species
   - Correlation analysis
   - Pattern identification

3. **Task 3: Visualization**
   - Line chart (trends)
   - Bar chart (comparison)
   - Histogram (distribution)
   - Scatter plot (relationships)
   - Heatmap (correlations)
   - Pie chart (composition)

### Best Practices Implemented
✓ Comprehensive comments and docstrings
✓ Clear section headers with visual separators
✓ Proper error handling with try-except blocks
✓ Professional plot customization (titles, labels, legends)
✓ Color-coded visualizations for clarity
✓ High-resolution output (300 DPI)
✓ Balanced use of matplotlib and seaborn
✓ Informative console output

---

## Key Findings Summary

### Dataset Characteristics
- Well-balanced dataset (50 samples per species)
- No missing values (clean data)
- Clear species separation
- Suitable for classification tasks

### Feature Analysis
- **Petal measurements** are the best species discriminators
- **Strong correlations** between petal length and width
- **Sepal width** is more independent than other features
- **Species-specific clustering** is clearly visible

### Distribution Insights
- Sepal length: roughly normal distribution
- Petal length: bimodal distribution (species-dependent)
- Numerical range: 0.1 to 7.9 cm across all features
- Most values fall within 1-2 standard deviations from mean

### Practical Implications
- Dataset is excellent for machine learning classification
- Petal features should be prioritized in predictive models
- High feature correlations suggest potential for dimensionality reduction
- Dataset is suitable for both supervised and unsupervised learning

---

## Submission Checklist

✓ **Task 1: Load and Explore**
  - ✓ Dataset loaded (Iris Dataset)
  - ✓ First rows displayed (.head())
  - ✓ Data types checked
  - ✓ Missing values analyzed
  - ✓ Data cleaned (no action needed)

✓ **Task 2: Basic Data Analysis**
  - ✓ Descriptive statistics computed (.describe())
  - ✓ Grouping by species performed
  - ✓ Mean values calculated per group
  - ✓ Patterns and insights identified
  - ✓ Correlation analysis included

✓ **Task 3: Data Visualization**
  - ✓ Line chart (sepal length trends)
  - ✓ Bar chart (average petal length)
  - ✓ Histogram (sepal length distribution)
  - ✓ Scatter plot (sepal vs petal length)
  - ✓ All plots customized with titles, labels, legends
  - ✓ Professional styling applied
  - ✓ High-resolution output saved

✓ **Additional Requirements**
  - ✓ Comprehensive error handling
  - ✓ Clear documentation
  - ✓ Professional code organization
  - ✓ Detailed insights provided
  - ✓ Multiple visualization formats

---

## Conclusion

This comprehensive data analysis project successfully demonstrates:
1. **Data manipulation** using pandas
2. **Statistical analysis** with meaningful insights
3. **Professional visualizations** with proper customization
4. **Error handling** for robust code
5. **Code organization** and documentation

The Iris dataset provides excellent material for understanding data analysis workflows, and the generated visualizations clearly communicate the characteristics and relationships within the data.

---

**Author**: Week 7 Python Assignment  
**Date**: November 2025  
**Status**: Complete ✓
