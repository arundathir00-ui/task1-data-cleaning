import pandas as pd

# Load dataset
df = pd.read_csv('marketing_campaign.csv', sep='\t')

# Handle missing values
df['Income'].fillna(df['Income'].median(), inplace=True)

# Remove duplicates
df.drop_duplicates(inplace=True)

# Convert date format
df['Dt_Customer'] = pd.to_datetime(df['Dt_Customer'], format='%d-%m-%Y')

# Rename columns
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_').str.replace('-', '_')

# Standardize text columns
df['education'] = df['education'].str.strip().str.title()
df['marital_status'] = df['marital_status'].str.strip().str.title()

# Save cleaned data
df.to_csv('cleaned_customer_data.csv', index=False)
