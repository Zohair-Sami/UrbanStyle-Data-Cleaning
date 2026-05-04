# Module 10 Assignment: Data Manipulation and Cleaning with Pandas
# UrbanStyle Customer Data Cleaning

# Import required libraries
import pandas as pd
import numpy as np
from datetime import datetime

# Welcome message
print("=" * 60)
print("URBANSTYLE CUSTOMER DATA CLEANING")
print("=" * 60)

from io import StringIO

# Simulated CSV content with intentional data issues
csv_content = """customer_id,first_name,last_name,email,phone,join_date,last_purchase,total_purchases,total_spent,preferred_category,satisfaction_rating,age,city,state,loyalty_status
CS001,John,Smith,johnsmith@email.com,(555) 123-4567,2023-01-15,2023-12-01,12,"1,250.99",Menswear,4.5,35,Tampa,FL,Gold
CS002,Emily,Johnson,emily.j@email.com,555.987.6543,01/25/2023,10/15/2023,8,$875.50,Womenswear,4,28,Miami,FL,Silver
CS003,Michael,Williams,mw@email.com,(555)456-7890,2023-02-10,2023-11-20,15,"2,100.75",Footwear,5,42,Orlando,FL,Gold
CS004,JESSICA,BROWN,jess.brown@email.com,5551234567,2023-03-05,2023-12-10,6,659.25,Womenswear,3.5,31,Tampa,FL,Bronze
CS005,David,jones,djones@email.com,555-789-1234,2023-03-20,2023-09-18,4,350.00,Menswear,,45,Jacksonville,FL,Bronze
CS006,Sarah,Miller,sarah_miller@email.com,(555) 234-5678,2023-04-12,2023-12-05,10,1450.30,Accessories,4,29,Tampa,FL,Silver
CS007,Robert,Davis,robert.davis@email.com,555.444.7777,04/30/2023,11/25/2023,7,$725.80,Footwear,4.5,38,Miami,FL,Silver
CS008,Jennifer,Garcia,jen.garcia@email.com,(555)876-5432,2023-05-15,2023-10-30,3,280.50,ACCESSORIES,3,25,Orlando,FL,Bronze
CS009,Michael,Williams,m.williams@email.com,5558889999,2023-06-01,2023-12-07,9,1100.00,Menswear,4,39,Jacksonville,FL,Silver
CS010,Emily,Johnson,emilyjohnson@email.com,555-321-6547,2023-06-15,2023-12-15,14,"1,875.25",Womenswear,4.5,27,Miami,FL,Gold
CS006,Sarah,Miller,sarah_miller@email.com,(555) 234-5678,2023-04-12,2023-12-05,10,1450.30,Accessories,4,29,Tampa,FL,Silver
CS011,Amanda,,amanda.p@email.com,(555) 741-8529,2023-07-10,,2,180.00,womenswear,3,32,Tampa,FL,Bronze
CS012,Thomas,Wilson,thomas.w@email.com,,2023-07-25,2023-11-02,5,450.75,menswear,4,44,Orlando,FL,Bronze
CS013,Lisa,Anderson,lisa.a@email.com,555.159.7530,08/05/2023,,0,0.00,Womenswear,,30,Miami,FL,
CS014,James,Taylor,jtaylor@email.com,555-951-7530,2023-08-20,2023-10-10,11,"1,520.65",Footwear,4.5,,Jacksonville,FL,Gold
CS015,Karen,Thomas,karen.t@email.com,(555) 357-9512,2023-09-05,2023-12-12,6,685.30,Womenswear,4,36,Tampa,FL,Silver
"""
customer_data_csv = StringIO(csv_content)

# TODO 1: Load and Explore the Dataset

# 1.1: Load dataset and display information
raw_df = pd.read_csv(customer_data_csv)

# 1.2: Assess quality issues
initial_missing_counts = raw_df.isna().sum()
initial_duplicate_count = raw_df.duplicated().sum()

# TODO 2: Handle Missing Values

# 2.1: count missing values
missing_value_report = raw_df.isna().sum()

# 2.2: Fill missing satisfaction_rating with median value
satisfaction_median = raw_df["satisfaction_rating"].median()
raw_df["satisfaction_rating"] = raw_df["satisfaction_rating"].fillna(satisfaction_median)

# 2.3 Fill missing last_purchase dates appropriately
date_fill_strategy = "drop"
new_raw_df = raw_df.dropna(subset=["last_purchase"])

# 2.4 Other missing values
df_no_missing = raw_df.copy()

# TODO 3:Correct Data Types

# 3.1: convert join_date and last_purchase to datetime
df_typed = df_no_missing.copy()
df_typed["join_date"] = pd.to_datetime(df_typed["join_date"], format="mixed", errors="coerce")
df_typed["last_purchase"] = pd.to_datetime(df_typed["last_purchase"], format="mixed", errors="coerce")

# 3.2 Convert total_spent to numeric
df_typed["total_spent"] = df_typed["total_spent"].str.replace("$", "")
df_typed["total_spent"] = df_typed["total_spent"].str.replace(",", "")
df_typed["total_spent"] = pd.to_numeric(df_typed["total_spent"], errors="coerce")

# 3.3 Ensure other numeric fields are correct

df_typed["total_purchases"] = pd.to_numeric(df_typed["total_purchases"])
df_typed["age"] = pd.to_numeric(df_typed["age"])

# TODO 4: Clean and Standardize Text Data

# 4.1: Standardize case
df_text_cleaned = df_typed.copy()
df_text_cleaned["first_name"] = df_text_cleaned["first_name"].str.title()
df_text_cleaned["last_name"]= df_text_cleaned["last_name"].str.title()

# 4.2: Standardize category names
df_text_cleaned["preferred_category"] = df_text_cleaned["preferred_category"].str.title()

# 4.3: Standardize phone numbers
phone_format = "(xxx) xxx-xxxx"
df_text_cleaned["phone"] = df_text_cleaned["phone"].str.replace("()", "", regex=False)
df_text_cleaned["phone"] = df_text_cleaned["phone"].str.replace("-", "", regex=False)
df_text_cleaned["phone"] = df_text_cleaned["phone"].str.replace(" ", "", regex=False)




# TODO 5: Remove Duplicates

# 5.1 Identify duplicate records
duplicate_count = df_text_cleaned.duplicated(subset="customer_id").sum()

# 5.2 Remove duplicates
df_no_duplicates = (df_text_cleaned.sort_values("last_purchase", ascending=True).drop_duplicates(subset="customer_id", keep="last"))

# TODO 6: Add Derived Features

# 6.1 Calculate days_since_last_purchase
df_no_duplicates["days_since_last_purchase"] = (
    pd.Timestamp.today() - df_no_duplicates["last_purchase"]
    ).dt.days

# 6.2 Calculate average_purchase_value (total_spent / total_purchases)
df_no_duplicates["average_purchase_value"] = (
    df_no_duplicates["total_spent"] / df_no_duplicates["total_purchases"]
)

# 6.3 Create a purchase_frequency category
df_no_duplicates["purchase_frequency_category"] = np.where(
    df_no_duplicates["total_purchases"] >= 10, "High",
    np.where(df_no_duplicates["total_purchases"] >= 5, "Medium", "Low")
)

# TODO 7: Clean up DataFrame

# 7.1 Rename columns to more readable formats
df_renamed = df_no_duplicates.rename(columns={
     "customer_id": "Customer Name",
     "first_name": "First Name",
     "last_name": "Last Name",
     "email": "Email",
     "phone": "Phone",
     "join_date": "Join Date",
     "last_purchase": "Last Purchase",
     "total_purchases": "Total Purchase",
     "total_spent": "Total Spent",
     "preferred_category": "Preferred Category",
     "satisfaction_rating": "Satisfaction Rating",
     "age": "Age",
     "city": "City",
     "state": "State",
     "loyalty_status": "Loyalty Status",
     "days_since_last_purchase": "Days Since Last Purchase",
     "average_purchase_value": "Average Purchase Value",
     "purchase_frequency_category": "Purchase Frequency Category"
 })    

# 7.2 Remove any unnecessary columns
df_final = df_renamed.drop(columns=["Email"])

# 7.3 Sort Data
df_final = df_final.sort_values("Total Spent", ascending=False)

# TODO 8: Generate Insight from Cleaned Data

# 8.1 Calculate average spent by loyalty_status
avg_spent_by_loyalty = df_final.groupby("Loyalty Status")["Total Spent"].mean()

# 8.2 Find top preferred categories by total_spent
category_revenue = (df_final.groupby("Preferred Category")["Total Spent"].sum().sort_values(ascending=False))

# 8.3 Calculate correlation between satisfaction_rating and total_spent
satisfaction_spend_corr = df_final["Satisfaction Rating"].corr(df_final["Total Spent"])
