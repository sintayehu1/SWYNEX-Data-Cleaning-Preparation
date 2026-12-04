# Data Cleaning and Preparation: Train Dataset

## 1. Project Overview

This project cleans and prepares a raw Train passenger dataset for analysis.

The cleaning process identifies and handles missing values, duplicate records, incorrect data types, inconsistent values, and invalid data.

## 2. Dataset Source

Dataset source:
https://www.kaggle.com/competitions/titanic/data?select=train.csv

## 3. Tools Used

- Python
- Pandas
- NumPy
- Jupyter Notebook

## 4. Dataset Before Cleaning

The raw dataset contained passenger information such as:
Summary statistics:         PassengerId    Survived      Pclass                     Name   Sex  ...       Parch  Ticket        Fare Cabin Embarked
count    891.000000  891.000000  891.000000                      891   891  ...  891.000000     891  891.000000   204      889
unique          NaN         NaN         NaN                      891     2  ...         NaN     681         NaN   147        3
top             NaN         NaN         NaN  Braund, Mr. Owen Harris  male  ...         NaN  347082         NaN    G6        S
freq            NaN         NaN         NaN                        1   577  ...         NaN       7         NaN     4      644
mean     446.000000    0.383838    2.308642                      NaN   NaN  ...    0.381594     NaN   32.204208   NaN      NaN
std      257.353842    0.486592    0.836071                      NaN   NaN  ...    0.806057     NaN   49.693429   NaN      NaN
min        1.000000    0.000000    1.000000                      NaN   NaN  ...    0.000000     NaN    0.000000   NaN      NaN
25%      223.500000    0.000000    2.000000                      NaN   NaN  ...    0.000000     NaN    7.910400   NaN      NaN
50%      446.000000    0.000000    3.000000                      NaN   NaN  ...    0.000000     NaN   14.454200   NaN      NaN
75%      668.500000    1.000000    3.000000                      NaN   NaN  ...    0.000000     NaN   31.000000   NaN      NaN
max      891.000000    1.000000    3.000000                      NaN   NaN  ...    6.000000     NaN  512.329200   NaN      NaN

[11 rows x 12 columns]

## 5. Cleaning Steps

### Missing Values

- Missing Age values were replaced with the median age.
- Missing Embarked values were replaced with the most frequent value.
- A CabinKnown column was created to identify whether cabin information existed.
- The original Cabin column was removed.

### Duplicate Records

Exact duplicate rows were identified and removed.

### Data Types

Numeric columns were converted to numeric data types. Text columns were converted to string data types.

### Inconsistent Values

- Sex values were converted to lowercase and standardized.
- Embarked values were converted to uppercase.
- Leading and trailing spaces were removed.

### Invalid Values

Age, Fare, Passenger Class, and Survival values were checked for invalid entries.

### New Variables

- FamilySize was created from SibSp and Parch.
- IsChild was created based on whether Age was below 18.

## 6. Output Files

- `data/raw/train.csv` - Original dataset
- `data/cleaned/train_cleaned.csv` - Cleaned dataset
- `notebooks/data_cleaning.ipynb` - Cleaning process
- `reports/cleaning_summary.csv` - Summary of changes

## 7. Final Result

The cleaned dataset is ready for analysis. It contains standardized values, appropriate data types, handled missing values, and useful new features.
Final shape: (891, 14)

Missing values:
PassengerId    0
Survived       0
Pclass         0
Name           0
Sex            0
Age            0
SibSp          0
Parch          0
Ticket         0
Fare           0
Embarked       0
CabinKnown     0
FamilySize     0
Ischild        0
dtype: int64

Duplicate records:
0

Data types:
PassengerId      int64
Survived         int64
Pclass           int64
Name               str
Sex                str
Age            float64
SibSp            int64
Parch            int64
Ticket             str
Fare           float64
Embarked           str
CabinKnown       int64
FamilySize       int64
Ischild          int64
dtype: object

Unique values in Sex:
<StringArray>
['male', 'female']
Length: 2, dtype: str

Unique values in Embarked:
<StringArray>
['S', 'C', 'Q']
Length: 3, dtype: str
Cleaned dataset saved to 'data/cleaned/train_cleaned.csv' successfully.