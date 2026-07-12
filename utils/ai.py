def generate_insights(df):

    insights=[]

    if df["Traffic_Status"].mode()[0]=="Heavy":
        insights.append(
            "Heavy traffic is the biggest operational bottleneck."
        )

    if df["Waiting_Time"].mean()>30:
        insights.append(
            "Warehouse waiting time exceeds optimal threshold."
        )

    if df["Asset_Utilization"].mean()<80:
        insights.append(
            "Increase fleet utilization."
        )

    if df["Inventory_Level"].mean()<250:
        insights.append(
            "Inventory replenishment recommended."
        )

    insights.append(
        f"Average Demand Forecast : {df['Demand_Forecast'].mean():.1f}"
    )

    return insights