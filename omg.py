import os
from analyzer import load_data, calculate_kpis
from insights import generate_insights
from analyzer import load_data, calculate_kpis, generate_charts



def main():
    # get the folder where this script exists
    base_dir = os.path.dirname(os.path.abspath(__file__))

    # build correct file path
    file = os.path.join(base_dir, "sample_data.csv")

    df = load_data(file)
    kpis = calculate_kpis(df)

    print("\n===== BUSINESS KPI REPORT =====\n")
    for key, value in kpis.items():
        print(f"{key}: {value}")

    print("\n===== AI GENERATED INSIGHTS =====\n")

    insights = generate_insights(kpis)
    for insight in insights:
        print("-", insight)

    generate_charts(df)
    print("\nCharts generated: category_revenue.png, monthly_sales.png")


if __name__ == "__main__":
    main()
