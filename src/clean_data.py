import pandas as pd

# Load the raw dataset
df = pd.read_csv("data/raw/train.csv")

# Display the first five rows
print(df.head())

# Display dataset size
print("Dataset shape:", df.shape)

# Display column information
print(df.info())

# Display summary statistics
print("Summary statistics:", df.describe(include="all"))
# Check for missing values
missing_values = df.isnull().sum()
print("Missing values per column:")
print(missing_values)
# Calculate the percentage of missing values per column
missing_percentage = (missing_values / len(df)) * 100
missing_report = pd.DataFrame({'Missing Count': missing_values, 
'Missing Percentage': missing_percentage.round(2)}).sort_values(by='Missing Percentage', ascending=False)
print("Missing values report:") 
print(missing_report)
# indentify duplicate rows
duplicate_count = df.duplicated().sum()
print("Number of duplicate records:", duplicate_count)
#duplicate records
duplicate_records = df[df.duplicated(keep=False)]
print("Duplicate records:", duplicate_records)
# drop duplicate records
df_cleaned = df.drop_duplicates()
print("Dataset shape after dropping duplicates:", df_cleaned.shape)
# current data types of each column
print("Current data types:", df.dtypes)

# convert numerical columns to numeric data types
numeric_columns = [
    "PassengerId",
    "Survived",
    "Pclass",
    "Age",
    "SibSp",
    "Parch",
    "Fare"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")
    print(f"Converted {column} to numeric data type.")
# convert categorical columns to text data types
categorical_columns = [
    "Name",
    "Sex",
    "Ticket",
    "Cabin",
    "Embarked"
]

for column in categorical_columns:
    df[column] = df[column].astype("str")
    print(f"Converted {column} to text data type.")
# standardize sex column values
df["Sex"] = df["Sex"].str.lower()

df["Sex"] = df["Sex"].replace({
    "m": "male",
    "f": "female"
})
print("Standardized sex column values.", df["Sex"])
# standardize embarked column values
df["Embarked"] = df["Embarked"].str.upper()
print("Standardized embarked column values.", df["Embarked"])
# check unique values for sex and embarked columns
print("Unique values in 'Sex' column:", df["Sex"].unique())
print("Unique values in 'Embarked' column:", df["Embarked"].unique())


# handle missing values for Age column by filling with median
df["Age"] = df["Age"].fillna(df["Age"].median())
# handle missing values for Embarked column by filling with mode
df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])
# handle missing values for Cabin column by filling with a default value
df["CabinKnown"] = df["Cabin"].notna().astype(int)
df = df.drop(columns=["Cabin"])

# Check invalid values in the dataset
print("Invalid ages:", (df["Age"] < 0).sum())
print("Invalid fares:", (df["Fare"] < 0).sum())
print("Invalid passenger classes:", (~df["Pclass"].isin([1, 2, 3])).sum())
print("Invalid survival values:", (~df["Survived"].isin([0, 1])).sum())
# Handle invalid values by replacing them with NaN
df.loc[df["Age"] < 0, "Age"] = pd.NA
df.loc[df["Fare"] < 0, "Fare"] = pd.NA
# fill missing values for Age and Fare columns after handling invalid values
df["Age"] = df["Age"].fillna(df["Age"].median())
df["Fare"] = df["Fare"].fillna(df["Fare"].median())

# create usefull variables for analysis
df["FamilySize"] = df["SibSp"] + df["Parch"] + 1
df["Ischild"] = (df["Age"] < 18).astype(int)

# final quality check
print("Final shape:", df.shape)

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate records:")
print(df.duplicated().sum())

print("\nData types:")
print(df.dtypes)

print("\nUnique values in Sex:")
print(df["Sex"].unique())

print("\nUnique values in Embarked:")
print(df["Embarked"].unique())

## finally save the cleaned dataset to a new CSV file
df.to_csv("data/cleaned/train_cleaned.csv", index=False)
print("Cleaned dataset saved to 'data/cleaned/train_cleaned.csv' successfully.")