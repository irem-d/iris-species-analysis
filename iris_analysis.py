# Mute unnecessary warnings to keep the console clean
def warn(*args, **kwargs):
    pass
import warnings
warnings.warn = warn

# Standard data science and visualization libraries
import os
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Verification message
print("Libraries successfully loaded and warnings suppressed.")


# Load the dataset from the local directory
df = pd.read_csv(r"C:\Users\İrem Demirtaş\Desktop\staj.d.2\Iris.csv") 

# Display the first 5 rows of the dataframe to inspect the data structure
print(df.head())



# 1. Total Number of Rows (Number of Observations)
# shape[0] returns the number of rows in the dataset
print(f"Total Number of Observations: {df.shape[0]}")

# 2. Column Names (Variables/Features)
# Converting the index object to a list for a cleaner display
print(f"Variable Names: {df.columns.tolist()}")

# 3. Data Types (Numerical vs. Categorical)
# Checking the data type of each feature to ensure correct analysis
print("\nData Types:")
print(df.dtypes)



# Method 1: Remove the 'Iris-' prefix using the vectorized .str.replace method
df['Species'] = df.Species.str.replace('Iris-', '')

# Alternative Method: Using a lambda function with .apply (useful for more complex string patterns)
# df['Species'] = df['Species'].apply(lambda x: x.replace('Iris-', ''))

# Inspect the first 5 rows to verify the changes
print("Data after removing the 'Iris-' prefix:")
print(df.head())



# 1. Species Distribution (Frequency Table)
# Checking for class balance in the target variable
print("--- Species Distribution ---")
print(df['Species'].value_counts())
print("-" * 30)

# 2. Basic Statistical Summary
# Generating descriptive statistics for numerical features
stats_df = df.describe()

# 3. Calculating 'Range': Max - Min
# Range is a crucial metric for understanding statistical dispersion
stats_df.loc['range'] = stats_df.loc['max'] - stats_df.loc['min']

# 4. Selecting key metrics and renaming for clarity
# Focusing on measures of central tendency and spread
out_fields = ['mean', '25%', '50%', '75%', 'range']
stats_df = stats_df.loc[out_fields]
stats_df.rename({'50%': 'median'}, inplace=True)

# Display the final summary table
print("--- Summary Statistics Table ---")
print(stats_df)



from pprint import pprint

# 1. Group by Species and calculate central tendency measures
species_stats = df.groupby('Species').agg(['mean', 'median'])
print("--- Mean and Median per Species ---")

# Fix: Use print() instead of display() for Spyder compatibility
print(species_stats)

# 2. Define a custom aggregation dictionary
# This structure allows us to apply specific statistical metrics to each feature dynamically
agg_dict = {field: ['mean', 'median'] for field in df.columns if field != 'Species'}

# Example: Customizing the dictionary for PetalLengthCm
if 'PetalLengthCm' in agg_dict:
    agg_dict['PetalLengthCm'] = 'max'

print("\n--- Generated Aggregation Dictionary ---")
pprint(agg_dict)

# 3. Apply the custom aggregation dictionary to the grouped data
custom_stats = df.groupby('Species').agg(agg_dict)
print("\n--- Customized Group Statistics ---")

# Fix: Use print() for console output
print(custom_stats)



### BEGIN SOLUTION
import matplotlib.pyplot as plt

# Initialize the axes object
# Note: %matplotlib inline is removed for Spyder compatibility
ax = plt.axes()

# Create the scatter plot
ax.scatter(df['SepalLengthCm'], df['SepalWidthCm'], color='teal', alpha=0.7)

# Set labels and title
ax.set(xlabel='Sepal Length (cm)',
       ylabel='Sepal Width (cm)',
       title='Sepal Length vs. Width (Iris Dataset)')

# In Spyder, this command renders the plot in the 'Plots' pane
plt.show()
### END SOLUTION



### BEGIN SOLUTION
import matplotlib.pyplot as plt

# Method 1: Plotting using the Matplotlib object-oriented interface
plt.figure(figsize=(8, 5))
ax = plt.axes()

# Creating the histogram
# bins=25: Divides the data into 25 intervals to show distribution density
# color='skyblue': Professional color choice for better visibility
ax.hist(df['PetalLengthCm'], bins=25, color='skyblue', edgecolor='black')

# Labeling the axes and title
ax.set(xlabel='Petal Length (cm)', 
       ylabel='Frequency',
       title='Distribution of Petal Lengths (Matplotlib)')

# Method 2: Plotting using the Pandas built-in wrapper (Alternative)
# We initialize a new figure to avoid overlapping with the previous plot
plt.figure(figsize=(8, 5))

# Pandas uses Matplotlib under the hood for its .plot.hist() method
ax2 = df['PetalLengthCm'].plot.hist(bins=25, color='salmon', edgecolor='black')

ax2.set(xlabel='Petal Length (cm)', 
        ylabel='Frequency', 
        title='Distribution of Petal Lengths (Pandas)')

# Render both plots in the Spyder 'Plots' pane
plt.show()
### END SOLUTION




### BEGIN SOLUTION
import matplotlib.pyplot as plt
import seaborn as sns

# Improve the visual aesthetics of the plots
# sns.set_context: Adjusts the scale of labels and lines for better readability
# sns.set_style: Adds a clean grid background to help estimate values
sns.set_context('notebook')
sns.set_style('whitegrid')

# Filter the data: We drop 'Id' as it is non-informative and 'Species' as it is non-numerical
plot_data = df.drop(columns=['Id', 'Species'], errors='ignore')

# 1. Overlayed Distribution: Visualizing all features in a single plot
# alpha=0.5: Crucial for seeing overlapping areas between different features
ax = plot_data.plot.hist(bins=25, alpha=0.5, figsize=(10, 6))
ax.set_xlabel('Size (cm)')
ax.set_title('Combined Distribution of All Numerical Features')

# 2. Subplots: Visualizing each feature in its own separate histogram
# grid=False: Keeps the focus on the data distribution
axList = plot_data.hist(bins=25, figsize=(12, 8), color='teal', edgecolor='black', grid=False)

# Refine labels for all subplots in the grid
# We iterate through the flattened array of axes to set appropriate labels
for ax in axList.flatten():
    if ax.get_subplotspec().is_last_row():
        ax.set_xlabel('Size (cm)')
        
    if ax.get_subplotspec().is_first_col():
        ax.set_ylabel('Frequency')

# Prevents subplot titles and labels from overlapping
plt.tight_layout() 
plt.show()
### END SOLUTION




### BEGIN SOLUTION
import matplotlib.pyplot as plt

# Grafik boyutunu ayarlayalım
plt.figure(figsize=(15, 10))

# 'Id' sütununu görselleştirmeye gerek yok, onu dışarıda bırakalım
# 'by' parametresi türlere göre gruplar, 'column' ise hangi özellikleri göreceğimizi seçer
plot_columns = ['SepalLengthCm', 'SepalWidthCm', 'PetalLengthCm', 'PetalWidthCm']

# Pandas boxplot metodunu çağıralım
df.boxplot(by='Species', column=plot_columns, layout=(2, 2), figsize=(15, 10))

# Başlıkları ve düzeni iyileştirelim
plt.suptitle('Türlere Göre Değişkenlerin Dağılımı ve Aykırı Değerler', fontsize=16)
plt.tight_layout(rect=[0, 0.03, 1, 0.95]) 

plt.show()
### END SOLUTION




### BEGIN SOLUTION
# 1. Reshaping the data into 'long' format (Melt/Stack operation)
# We drop the 'Id' column, group by 'Species', and stack the numerical columns
plot_data = (df
             .drop(columns=['Id'], errors='ignore') # Remove Id if it exists
             .set_index('Species')
             .stack()
             .to_frame()
             .reset_index()
             .rename(columns={0: 'size', 'level_1': 'measurement'})
            )

# Verify the transformation by printing the first 5 rows
# Using print() instead of display() for Spyder console compatibility
print("Reshaped Data (Long Format):")
print(plot_data.head())
### END SOLUTION



### BEGIN SOLUTION
import seaborn as sns
import matplotlib.pyplot as plt

# Visual style configuration
# sns.set_style: Using 'white' for a clean, professional look
# sns.set_context: Ensuring labels are readable for a 'notebook' presentation
sns.set_style('white')
sns.set_context('notebook')
sns.set_palette('dark')

# Initialize the figure size
plt.figure(figsize=(12, 6))

# Seaborn boxplot: 
# x: Represents the measurement type (SepalLength, PetalWidth, etc.)
# y: Represents the actual numerical value (size)
# hue: Differentiates the boxes by flower Species
sns.boxplot(x='measurement', y='size', hue='Species', data=plot_data)

# Enhancing the plot aesthetics
plt.title('Comparative Distribution of Iris Measurements by Species', fontsize=14)
plt.xticks(rotation=45) # Rotate x-axis labels for better readability
plt.legend(title='Flower Species', bbox_to_anchor=(1.05, 1), loc='upper left')

# Render the plot in the Spyder 'Plots' pane
plt.show()
### END SOLUTION


### BEGIN SOLUTION
import seaborn as sns
import matplotlib.pyplot as plt

# Using 'talk' context to make labels and points larger and more readable for presentations
sns.set_context('talk')

# Pairplot: Visualizes pairwise relationships across the entire dataset
# - We drop 'Id' as it is a non-informative identifier, not a feature.
# - 'hue' differentiates the data points by Species, revealing clusters.
# - 'palette' sets a professional color scheme (husl).
sns.pairplot(df.drop(columns=['Id'], errors='ignore'), hue='Species', palette='husl')

# Display the plot in the Spyder 'Plots' pane
plt.show()
### END SOLUTION
