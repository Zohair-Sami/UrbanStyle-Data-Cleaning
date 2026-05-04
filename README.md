# UrbanStyle-Data-Cleaning
📌 Overview
This project focuses on data cleaning and manipulation using Pandas. It simulates messy customer data and applies various cleaning techniques to prepare the dataset for analysis.
The goal is to transform raw, inconsistent data into a structured and usable format while extracting meaningful insights.

⚙️ Technologies Used


Python


Pandas


NumPy


Datetime



📁 Features
1. Data Loading & Exploration


Loads a simulated CSV dataset with intentional errors


Identifies:


Missing values


Duplicate records


Data inconsistencies





2. Handling Missing Data


Fills missing satisfaction ratings using the median


Removes rows with missing last purchase dates


Reviews overall missing value patterns



3. Data Type Correction


Converts:


join_date and last_purchase → datetime


total_spent → numeric (removes $ and commas)


Other fields → correct numeric types





4. Data Cleaning & Standardization


Standardizes text formatting:


Names → title case


Categories → consistent format




Cleans phone numbers by removing symbols and spaces



5. Duplicate Removal


Identifies duplicate customer records


Keeps the most recent record based on last purchase



6. Feature Engineering
Adds new useful columns:


Days Since Last Purchase


Average Purchase Value


Purchase Frequency Category (High / Medium / Low)



7. Data Transformation


Renames columns for readability


Removes unnecessary columns (e.g., Email)


Sorts dataset by total spending



8. Data Insights
Generates key business insights:


Average spending by loyalty status


Top-performing product categories


Correlation between satisfaction and spending



▶️ How to Run


Install required libraries:


pip install pandas numpy


Run the script:


python module10-assignment.py

📌 Notes


Dataset is simulated and includes intentional errors for practice


Focus is on real-world data cleaning techniques


Demonstrates a full data preprocessing workflow



👤 Author
Created as part of a data cleaning and preprocessing assignment.

If you want, I can make this shorter (for submission) or more advanced (for GitHub portfolio).
