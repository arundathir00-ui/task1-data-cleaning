# Task 1: Data Cleaning and Preprocessing

## Dataset Used
**Customer Personality Analysis** from Kaggle  
Original file: `marketing_campaign.csv`

## Tools
- Python 3
- Pandas

## Cleaning Steps Performed

1. **Handled Missing Values:**
   - Filled missing values in `Income` using the median.

2. **Removed Duplicates:**
   - Removed any duplicate rows.

3. **Standardized Column Names:**
   - Converted all column names to snake_case.

4. **Converted Date Format:**
   - Converted `Dt_Customer` to `datetime` format.

5. **Standardized Categorical Text:**
   - Cleaned `Education` and `Marital_Status` values for consistency.

## Files Included
- `cleaned_customer_data.csv`
- `clean_data.py`
- `README.md`
