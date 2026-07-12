def generate_insights(df):

    insights = []

    # Delay Rate
    delay_rate = (df["Logistics_Delay"].sum() / len(df)) * 100

    if delay_rate > 50:
        insights.append(
            "⚠ More than 50% of shipments are delayed. Improve transportation planning."
        )
    else:
        insights.append(
            "✅ Shipment delay rate is under control."
        )

    # Waiting Time
    if df["Waiting_Time"].mean() > 30:
        insights.append(
            "⏳ Average waiting time is high. Warehouse scheduling should be optimized."
        )

    # Traffic
    traffic = df["Traffic_Status"].mode()[0]

    insights.append(
        f"🚦 Most common traffic condition: {traffic}"
    )

    # Delay Reason
    reason = df["Logistics_Delay_Reason"].mode()[0]

    insights.append(
        f"🚚 Major delay reason: {reason}"
    )

    # Asset Utilization
    utilization = df["Asset_Utilization"].mean()

    if utilization < 80:
        insights.append(
            "📦 Fleet utilization is below optimal levels."
        )
    else:
        insights.append(
            "🚛 Fleet utilization is healthy."
        )

    # Demand Forecast
    demand = df["Demand_Forecast"].mean()

    insights.append(
        f"📈 Average Demand Forecast: {demand:.1f}"
    )

    return insights