import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r'E:\Data Analytics\Banking domain Analysis\Banking domain Analysis\Banking.csv')
print(df.head())
print(df.info())
#generate all statistics of the dataset
print(df.describe())
print(df.shape)


bins = [0, 100000, 300000, float('inf')]
labels = ['Low', 'Medium', 'High']
df['Income_Band'] = pd.cut(df['Estimated Income'], bins=bins, labels=labels, right=False)
print(df['Income_Band'].value_counts().plot(kind='bar'))
plt.show()


# UNIVARIATE/BIVARIATE ANALYSIS ON CATEGORICAL DATA


#examine the distribution of unique categories in categorical columns
categorical_cols = df[['BRId', 'GenderId','IAId','Amount of Credit Cards','Nationality','Occupation','Fee Structure', 'Loyalty Classification', 'Properties Owned', 'Risk Weighting', 'Income_Band']].columns
for col in categorical_cols:
    print(f"Unique categories in {col}: {df[col].value_counts()}")



# If remove hue then it becomes univariate analysis, othe wise it is bivariate analysis 
# can change the hue with different column to change the insights
for i, predictor in enumerate(df[['BRId', 'GenderId','IAId','Amount of Credit Cards','Nationality','Occupation','Fee Structure', 'Loyalty Classification', 'Properties Owned', 'Risk Weighting', 'Income_Band']].columns):
    plt.figure(i)
    sns.countplot(data=df, x=predictor, hue='Nationality')    
    plt.show()

# on occupation
for col in categorical_cols:
    if col == "Occupation":
        continue
    plt.figure(figsize=(8,4))
    sns.histplot(df[col])
    plt.title('Histogram of Occupation Count')
    plt.xlabel(col)
    plt.ylabel('Count')
    plt.show()


#NUMERICAL ANALYSIS
numerical_cols = ['Fee Structure','Age', 'Estimated Income', 'Superannuation Savings', 'Credit Card Balance', 'Bank Loans', 'Bank Deposits', 'Checking Accounts', 'Saving Accounts', 'Foreign Currency Account', 'Business Lending']

# Univariate analysis and visualization
plt.figure(figsize=(15, 10))
for i, col in enumerate(numerical_cols):
    plt.subplot(4, 3, i + 1)
    sns.histplot(df[col], kde=True)
    plt.title(col)
plt.tight_layout()
plt.show()


# Select numerical columns for correlation analysis
numerical_cols = ['Age', 'Estimated Income', 'Superannuation Savings', 'Credit Card Balance',
                  'Bank Loans', 'Bank Deposits', 'Checking Accounts', 'Saving Accounts',
                  'Foreign Currency Account', 'Business Lending', 'Properties Owned']

# Calculate the correlation matrix
correlation_matrix = df[numerical_cols].corr()

# Create a heatmap of the correlation matrix
plt.figure(figsize=(12, 10))
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".2f")
plt.title('Correlation Matrix of Numerical Features')
plt.show()


pairs_to_plot = [
    ('Bank Deposits', 'Saving Accounts'),
    ('Checking Accounts', 'Saving Accounts'),
    ('Checking Accounts', 'Foreign Currency Account'),
    ('Age', 'Superannuation Savings'),
    ('Estimated Income', 'Checking Accounts'),
    ('Bank Loans', 'Credit Card Balance'),
    ('Business Lending', 'Bank Loans'),
]


for x_col, y_col in pairs_to_plot:
    plt.figure(figsize=(8, 6))
    sns.regplot(
        data=df,
        x=x_col,
        y=y_col,
        scatter_kws={'alpha': 0.4},     # semi-transparent points
        line_kws={'color': 'red'}       # best-fit line color
    )
    plt.title(f'Relationship between {x_col} and {y_col}', fontsize=14)
    plt.xlabel(x_col, fontsize=12)
    plt.ylabel(y_col, fontsize=12)
    plt.tight_layout()
    plt.show()