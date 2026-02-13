def generate_insights(kpis):

    insights = []

    # retention analysis
    if kpis["Customer Retention %"] < 40:
        insights.append("Low customer retention detected. Consider loyalty programs or repeat-purchase discounts.")

    # category analysis
    if kpis["Top Category"] == "Electronics":
        insights.append("Electronics drives most revenue. Increase stock and marketing budget in this category.")

    # order value analysis
    if kpis["Average Order Value"] < 5000:
        insights.append("Average order value is low. Introduce bundles or upselling strategies.")

    # revenue summary
    insights.append(f"The business generated total revenue of ₹{int(kpis['Total Revenue'])} in the given period.")

    return insights
