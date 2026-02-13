import pandas as pd

import matplotlib.pyplot as plt


def load_data(file):
    # read dataset
    df = pd.read_csv(file)

    # convert date column
    df['Date'] = pd.to_datetime(df['Date'])

    # create revenue column
    df['Revenue'] = df['Price'] * df['Quantity']

    return df


def calculate_kpis(df):
    total_revenue = df['Revenue'].sum()
    total_orders = len(df)
    avg_order_value = total_revenue / total_orders

    # best performing category
    top_category = df.groupby('Category')['Revenue'].sum().idxmax()

    # customer retention
    repeat_customers = df['CustomerID'].value_counts()
    retention_rate = (repeat_customers[repeat_customers > 1].count() / repeat_customers.count()) * 100

    return {
        "Total Revenue": round(total_revenue, 2),
        "Total Orders": total_orders,
        "Average Order Value": round(avg_order_value, 2),
        "Top Category": top_category,
        "Customer Retention %": round(retention_rate, 2)
    }
def generate_charts(df):

    # revenue by category
    category_sales = df.groupby('Category')['Revenue'].sum()
    category_sales.plot(kind='bar', title='Revenue by Category')
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.savefig("category_revenue.png")
    plt.clf()

    # monthly sales trend
    df['Month'] = df['Date'].dt.to_period('M')
    monthly_sales = df.groupby('Month')['Revenue'].sum()
    monthly_sales.plot(kind='line', marker='o', title='Monthly Revenue Trend')
    plt.ylabel("Revenue")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("monthly_sales.png")
    plt.clf()
