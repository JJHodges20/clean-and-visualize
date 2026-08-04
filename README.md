Overview

This project uses pandas and matplotlib to clean, analyze, and visualize a messy sales dataset. The program standardizes inconsistent text values, converts data types, removes invalid records, summarizes sales information, and saves multiple charts to a PNG file.

Features

The program:

Removes rows with missing product names
Standardizes product and region names
Converts sales values from strings to numbers
Removes invalid and negative sales values
Removes duplicate rows
Converts dates to pandas datetime values
Calculates total sales by product
Calculates daily sales totals
Displays summary statistics
Creates and saves:
A bar chart of total sales by product
A line chart of daily sales
A histogram of sales values
Requirements
Python 3.x
pandas
matplotlib

Install the required packages with:

pip install pandas matplotlib

Or use:

pip install -r requirements.txt
Project Structure
clean_and_visualize/
├── main.py
├── requirements.txt
├── README.md
└── output/
    └── charts.png
Running the Program
python main.py

The program prints the data before and after cleaning, displays sales summaries in the terminal, and saves the charts to:

output/charts.png
Learning Objectives

This project demonstrates:

Data cleaning with pandas
Handling missing and invalid values
String standardization
Type conversion
Grouping and aggregation
Data visualization with matplotlib
Saving charts to files
Organizing output files in a project folder