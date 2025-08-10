import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set the path to your Excel file
file_path = "Bike_Sales_VLOOKUP.xlsx"

# Check if the file exists
if not os.path.exists(file_path):
    print(f"❌ Excel file not found: {file_path}")
    exit()

# Load the Excel file
df = pd.read_excel(file_path, engine='openpyxl')

# Clean column names (remove leading/trailing spaces)
df.columns = df.columns.str.strip()

# Print available columns for debugging
print("✅ Columns found in Excel file:")
print(df.columns.tolist())

# Check if required columns exist
required_columns = ['Sales_Order #', 'Product', 'Order_Quantity', 'Cost', 'Revenue']
missing = [col for col in required_columns if col not in df.columns]
if missing:
    print(f"❌ Missing columns in Excel file: {missing}")
    exit()

# Ensure Sales_Order# is treated as string with leading zeros
df['Sales_Order #'] = df['Sales_Order #'].astype(str).str.zfill(9)

def vlookup_and_plot(order_number):
    """
    Looks up a sales order and generates a bar chart showing:
    - Order Quantity
    - Cost
    - Revenue
    The chart is saved as a PNG file in the current directory.
    """
    order_number = str(order_number).zfill(9)
    result = df[df['Sales_Order #'] == order_number]

    if result.empty:
        print(f"❌ Sales order '{order_number}' not found.")
        return

    # Extract relevant fields
    product = result.iloc[0]['Product']
    quantity = result.iloc[0]['Order_Quantity']
    cost = result.iloc[0]['Cost']
    revenue = result.iloc[0]['Revenue']

    # Prepare data for chart
    chart_data = {
        'Metric': ['Order_Quantity', 'Cost', 'Revenue'],
        'Value': [quantity, cost, revenue]
    }
    chart_df = pd.DataFrame(chart_data)

    # Create bar chart
    sns.set(style="whitegrid")
    plt.figure(figsize=(8, 5))
    sns.barplot(x='Metric', y='Value', data=chart_df, palette='viridis')
    plt.title(f"Sales Order: {order_number}\nProduct: {product}", fontsize=14)
    plt.ylabel("Value")
    plt.tight_layout()

    # Save chart as image
    output_path = "sales_order_chart.png"
    plt.savefig(output_path)
    plt.close()

    print(f"✅ Chart successfully saved as: {output_path}")

# 🔍 Run the function with a sample order number
vlookup_and_plot("000261274")
