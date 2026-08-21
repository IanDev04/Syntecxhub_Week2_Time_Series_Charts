# Syntecxhub Week 2 - Time Series Sales Analysis

## Project Overview

This project performs time series analysis and visualization of sales data using Python. The project analyzes sales records across different dates and product categories to identify sales trends and patterns over time. The analysis includes data quality checks, trend identification, and visual insights

# Project Objectives
- Load and process sales data using Pandas. 
- Convert date values into a datetime format
- Perform data quality checks like missing values and duplicates
- Analyze sales trends over time with moving averages
- Calculate monthly total sales and identify peak months
- Compare total sales across pruduct categories. 
- Visualize sales data using Matplotlib
- Generate insights with annotations and summary statistics
- Save charts and export summary data

## Project Dataset
The dataset contains sales records with the following columns:
- Date: Date of the sales transaction (daily data)
- Category: Product category (Electronics, Clothing, Furniture, Groceries)
- Sale: Sales amount in Rands

The dataset contains 48 sales records covering January to December 2025

## Technologies Used

- Python
- Pandas (data manipulation)
- NumPy (numerical operations)
- Matplotlib (data visualization)
- Git & GitHub (version control)

## Visualization
The project generates 4 charts:

1. Daily sales with moving average:
Line chart showing daily sales with a 7-day moving average to smooth out fluctuations. Helps identify the underlying trend behind daily variations

2. Monthly Sales Trend Chart: 
Line chart showing total sales per month. Includes annotation highlighting the peak performing month. 

3. Sales by Category Chart:
Bar chart comparing total sales across product categories. Includes rand amount labels on top of each bar

4. Sales Distribution Chart: 
Pie chart showing each category's percentage contribution. Top category is slightly exploded for emphasis


## Key Insights Generated

- Total revenue and average monthly sales
- Best and worst performing months
- Category rankings and contributions
- Growth rate from January to December
- Half-year comparison (H1 vs H2)


## Project Structure

Syntecxhub_Week2_Time_Series_Charts/
|
|- charts/
|   |- category_sales.png
|   |- monthly_trend_annotated.png
|   |- sales_pie_chart.png
|   |- sales_trend_with_moving_avg.png
|   |- summary.txt
|
|
|- data/
    |- sales_data.csv
|
|
|- src/
    |- sales_analysis.py
|
|
|- .gitignore
|- README.md
|- requirements.txt

## Notes

- Created as part of Syntexhub Week 2 internship task
- All charts saved at 300 DPI for good quality
- Generated with Python 