# 🔍 VLOOKUP Simulation with Python + Chart Visualization

This project replicates the functionality of Excel's `VLOOKUP` using Python and visualizes the results as a bar chart. It allows users to search for a specific sales order from a large dataset and view key metrics such as **Product**, **Order Quantity**, **Cost**, and **Revenue**—all rendered in a clean, shareable chart.

---

## 📦 Features

- Simulates Excel's `VLOOKUP` using `pandas`
- Handles leading zeros in order numbers
- Gracefully manages missing entries with `"Not Found"` fallback
- Generates a bar chart using `matplotlib` and `seaborn`
- Saves chart as a `.png` image in the project folder

---

## 📁 Dataset

The project uses a sample Excel file:  
**`Bike Sales_VLOOKUP.xlsx`**  
This file contains 752 rows of Q4 2021 bike sales data.

Ensure the following columns exist in your dataset:
- `Sales_Order#`
- `Product`
- `Order_Quantity`
- `Cost`
- `Revenue`

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/your-username/vlookup-python-chart.git
cd vlookup-python-chart
