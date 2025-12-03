# Weather Data Visualizer Project

## Goal

The goal of this project is to practice **data analysis and visualization** using Python. We take raw, real-world weather data, clean it up, calculate statistics, and create charts to understand local climate trends.

---

## How It Works (Methodology)

The project follows these main steps:

1.  **Acquisition:** Download a CSV file containing weather records (temperature, rainfall, etc.).
2.  **Cleaning (Pandas):**
    * Fix missing values (NaNs).
    * Convert date columns into the correct format.
    * Keep only the necessary columns (e.g., Temperature, Humidity).
3.  **Analysis (NumPy & Pandas):**
    * Calculate daily, monthly, and yearly statistics (average, min, max).
    * Group the data by month or season to find aggregate totals (e.g., total monthly rainfall).
4.  **Visualization (Matplotlib):** Create informative charts to show the data:
    * Line chart for temperature trends.
    * Bar chart for monthly rainfall.
    * Scatter plot showing the relationship between humidity and temperature. 

---

## Project Outputs

The final script saves three main types of results:

1. The processed, clean version of the original weather data.
2. All saved charts (PNG images) generated from the analysis.
3. A written report detailing the key insights and trends found in the data (e.g., the warmest month, the rainiest season, etc.).

---

## Key Insights Gained

By completing this project, we can answer questions like:

-- What was the **average temperature** for the entire year?
-- Which month had the **highest total rainfall**?
-- Is there a strong relationship between **humidity and temperature**?
