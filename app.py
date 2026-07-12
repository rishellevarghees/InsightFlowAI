import streamlit as st
import pandas as pd
import plotly.express as px

from utils.cleaner import load_data, clean_data
from utils.predictor import train_model
from utils.ai import generate_insights

st.set_page_config(page_title="InsightFlow AI", layout="wide", page_icon="🚚")

# ==================== GLOBAL STYLE ====================
st.markdown("""
<style>

/* Main App Background */
.stApp {
    background-color: #F7F9FC;
}

/* Main Container */
.block-container {
    padding-top: 2rem;
    padding-left: 2rem;
    padding-right: 2rem;
}

/* Headers */
h1 {
    color: #1E3A5F;
    font-weight: 800;
}

h2, h3 {
    color: #1E3A5F;
}

p, span, label, .stMarkdown, .stCaption {
    color: #2E3A46 !important;
}

/* Metric Cards */
[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #D9E2EC;
    border-left: 4px solid #2C6FBB;
    border-radius: 12px;
    padding: 18px;
    box-shadow: 0px 2px 8px rgba(30, 58, 95, 0.08);
}

/* Metric label (e.g. "Shipments") */
[data-testid="stMetricLabel"] {
    color: #5C6B7A !important;
    font-weight: 600;
}

/* Metric value (e.g. "1000") */
[data-testid="stMetricValue"] {
    color: #1E3A5F !important;
    font-weight: 800;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #D9E2EC;
}

section[data-testid="stSidebar"] * {
    color: #2E3A46 !important;
}

/* File uploader box text */
[data-testid="stFileUploaderDropzone"] {
    background-color: #F7F9FC;
    border: 1px dashed #2C6FBB;
    border-radius: 10px;
}

/* Buttons */
.stButton > button, .stDownloadButton > button {
    background-color: #2C6FBB;
    color: #FFFFFF;
    border-radius: 8px;
    font-weight: 700;
    border: none;
}

.stButton > button:hover, .stDownloadButton > button:hover {
    background-color: #1E3A5F;
    color: #FFFFFF;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    border-radius: 10px;
    border: 1px solid #D9E2EC;
}

/* Section divider spacing */
hr {
    border-color: #D9E2EC !important;
}

/* Expander header text */
.streamlit-expanderHeader {
    color: #1E3A5F !important;
    font-weight: 600;
}

/* Info/success/error boxes get subtle rounded corners */
[data-testid="stAlert"] {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# ==================== HEADER ====================
st.title("🚚 InsightFlow AI")
st.caption("AI-Powered Supply Chain Intelligence & Business Analytics Platform")
st.markdown(
    "Analyze logistics performance, predict shipment delays, "
    "monitor KPIs, and generate actionable business insights."
)

# ==================== LOAD DATA ====================
uploaded_file = st.sidebar.file_uploader("Upload Logistics Dataset", type=["csv"])

if uploaded_file is not None:
    df = load_data(uploaded_file)
else:
    df = load_data("data/smart_logistics_dataset.csv")

df = clean_data(df)

st.info("""
🚚 **AI-Powered Supply Chain Analytics Dashboard**

✔ Shipment Monitoring &nbsp;&nbsp; 
✔ Machine Learning Delay Prediction &nbsp;&nbsp;
✔ Interactive Business Analytics
""")

# ==================== SIDEBAR ====================
st.sidebar.image("https://img.icons8.com/color/96/truck.png", width=80)
st.sidebar.title("InsightFlow AI")
st.sidebar.markdown("---")
st.sidebar.write("Supply Chain Analytics")
st.sidebar.markdown("---")

truck_search = st.sidebar.text_input("Search Asset ID")

if truck_search:
    filtered = df[df["Asset_ID"].str.contains(truck_search, case=False)]
    st.dataframe(filtered)

# ==================== KPIs ====================
delay_rate = (df["Logistics_Delay"].sum() / len(df)) * 100
on_time = 100 - delay_rate

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric("🚚 Shipments", len(df))

with col2:
    st.metric("⚠ Delayed", int(df["Logistics_Delay"].sum()))

with col3:
    st.metric("⏳ Avg Waiting", round(df["Waiting_Time"].mean(), 2))

with col4:
    st.metric("📦 Avg Inventory", round(df["Inventory_Level"].mean(), 1))

with col5:
    st.metric("✅ On-Time Delivery %", f"{on_time:.1f}%")

# ==================== DATASET PREVIEW ====================
with st.expander("📋 View Dataset Preview"):
    st.dataframe(df.head(20))

st.divider()

# ==================== SHIPMENT STATUS ====================
st.subheader("📦 Shipment Status Distribution")

shipment_counts = df["Shipment_Status"].value_counts().reset_index()
shipment_counts.columns = ["Shipment_Status", "Count"]

fig = px.bar(
    shipment_counts,
    x="Shipment_Status",
    y="Count",
    color="Shipment_Status",
    title="Shipment Status",
)
st.plotly_chart(fig, use_container_width=True)
st.divider()

# ==================== TRAFFIC STATUS ====================
st.subheader("🚦 Traffic Status")

traffic = df["Traffic_Status"].value_counts().reset_index()
traffic.columns = ["Traffic_Status", "Count"]

fig2 = px.pie(traffic, names="Traffic_Status", values="Count", title="Traffic Distribution")
st.plotly_chart(fig2, use_container_width=True)
st.divider()

# ==================== DELAY REASONS ====================
st.subheader("⏳ Delay Reasons")

delay_reason = df["Logistics_Delay_Reason"].value_counts().reset_index()
delay_reason.columns = ["Reason", "Count"]

fig3 = px.bar(delay_reason, x="Reason", y="Count", color="Reason", title="Top Delay Reasons")
st.plotly_chart(fig3, use_container_width=True)
st.divider()

# ==================== MAP ====================
st.subheader("🗺️ Live Shipment Locations")

fig4 = px.scatter_map(
    df,
    lat="Latitude",
    lon="Longitude",
    color="Shipment_Status",
    hover_name="Asset_ID",
    hover_data=["Traffic_Status", "Waiting_Time", "Inventory_Level"],
    zoom=1,
    height=600,
)
st.plotly_chart(fig4, use_container_width=True)
st.divider()

# ==================== ML DELAY PREDICTION ====================
st.subheader("🤖 AI Delay Prediction")

accuracy, importance = train_model(df)
importance_df = (
    pd.DataFrame(importance.items(), columns=["Feature", "Importance"])
    .sort_values(by="Importance", ascending=False)
)

fig5 = px.bar(
    importance_df.head(10),
    x="Importance",
    y="Feature",
    orientation="h",
    title="Top 10 Important Features",
)
st.plotly_chart(fig5, use_container_width=True)
st.success(f"Model Accuracy: {accuracy * 100:.2f}%")
st.divider()

# ==================== AI-GENERATED INSIGHTS ====================
st.subheader("🧠 AI-Generated Insights")
insights = generate_insights(df)

# Normalize whatever generate_insights returns (list, dict, or Series)
# into a clean list of strings so it renders as readable bullet points
# instead of raw indexed output.
if isinstance(insights, dict):
    insight_list = list(insights.values())
elif hasattr(insights, "tolist"):
    insight_list = insights.tolist()
else:
    insight_list = list(insights)

for point in insight_list:
    st.markdown(f"- {point}")

st.divider()

# ==================== DOWNLOAD ====================
st.download_button(
    label="📥 Download Processed Dataset",
    data=df.to_csv(index=False),
    file_name="processed_supply_chain.csv",
    mime="text/csv",
)
st.divider()

# ==================== WAITING VS INVENTORY ====================
st.subheader("🔥 Waiting Time vs Inventory")

fig6 = px.scatter(
    df,
    x="Waiting_Time",
    y="Inventory_Level",
    color="Logistics_Delay",
    hover_data=["Asset_ID"],
    title="Delay Pattern Analysis",
)
st.plotly_chart(fig6, use_container_width=True)
st.divider()

# ==================== MONTHLY TREND ====================
st.subheader("📅 Monthly Shipment Trend")

monthly = df.copy()
monthly["Month"] = monthly["Timestamp"].dt.month_name()
monthly_data = monthly.groupby("Month").size().reset_index(name="Shipments")

month_order = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
]
monthly_data["Month"] = pd.Categorical(monthly_data["Month"], categories=month_order, ordered=True)
monthly_data = monthly_data.sort_values("Month")

fig7 = px.line(monthly_data, x="Month", y="Shipments", markers=True, title="Monthly Shipment Volume")
st.plotly_chart(fig7, use_container_width=True)
st.divider()

# ==================== ASSET UTILIZATION ====================
st.subheader("🚛 Asset Utilization")

asset = df.groupby("Asset_ID")["Asset_Utilization"].mean().reset_index()

fig8 = px.bar(asset, x="Asset_ID", y="Asset_Utilization", color="Asset_Utilization", title="Average Asset Utilization")
st.plotly_chart(fig8, use_container_width=True)

delay_percentage = (df["Logistics_Delay"].sum() / len(df)) * 100

fig9 = px.pie(
    values=[delay_percentage, 100 - delay_percentage],
    names=["Delayed", "On Time"],
    title="Overall Delivery Performance",
)
st.plotly_chart(fig9, use_container_width=True)
st.divider()

# ==================== DELAY SIMULATOR ====================
st.subheader("🎛️ Shipment Delay Risk Simulator")
st.caption("A simple rule-based scenario tool — not connected to the ML model above.")

waiting = st.slider("Waiting Time", 0, 120, 30)
inventory = st.slider("Inventory", 0, 500, 250)
temperature = st.slider("Temperature", -10, 50, 25)

risk = 0

if waiting > 45:
    risk += 1

if inventory < 150:
    risk += 1

if temperature > 35:
    risk += 1

if risk >= 2:
    st.error("⚠ High Risk of Delay")
else:
    st.success("✅ Shipment Likely On Time")
st.divider()

# ==================== CORRELATION HEATMAP ====================
st.subheader("📊 Correlation Heatmap")

numeric_df = df.select_dtypes(include="number")
fig10 = px.imshow(
    numeric_df.corr(),
    text_auto=".2f",
    color_continuous_scale="Blues",
    aspect="auto",
    title="Correlation Matrix"
)

fig10.update_layout(
    height=850,
    font=dict(size=14),
    margin=dict(l=20, r=20, t=50, b=20)
)
st.plotly_chart(fig10, use_container_width=True)
st.divider()

# ==================== OPERATIONAL KPIs (single, de-duplicated) ====================
st.subheader("📈 Operational KPIs")

c1, c2 = st.columns(2)

with c1:
    st.metric("Average Temperature", round(df["Temperature"].mean(), 1))
    st.metric("Average Humidity", round(df["Humidity"].mean(), 1))

with c2:
    st.metric("Average Demand", round(df["Demand_Forecast"].mean(), 1))
    st.metric("Average Asset Utilization", round(df["Asset_Utilization"].mean(), 1))

st.divider()

# ==================== DELAY REASON SUMMARY ====================
st.subheader("📋 Delay Reason Summary")

summary = df["Logistics_Delay_Reason"].value_counts().reset_index()
summary.columns = ["Reason", "Occurrences"]
st.dataframe(summary)
st.divider()

# ==================== DATASET STATS ====================
st.subheader("📑 Dataset Report")

r1, r2, r3 = st.columns(3)
r1.metric("Rows", df.shape[0])
r2.metric("Columns", df.shape[1])
r3.metric("Missing Values", df.isnull().sum().sum())
st.write(df.dtypes)
st.divider()

# ==================== DEMAND FORECAST ====================
st.subheader("📈 Demand Forecast")

fig11 = px.line(df.sort_values("Timestamp"), x="Timestamp", y="Demand_Forecast", title="Demand Forecast Over Time")
st.plotly_chart(fig11, use_container_width=True)
st.divider()

# ==================== TEMPERATURE VS DELAY ====================
st.subheader("🌡 Temperature vs Delay")

fig12 = px.box(df, x="Logistics_Delay", y="Temperature", color="Logistics_Delay")
st.plotly_chart(fig12, use_container_width=True)
st.divider()

# ==================== FOOTER ====================
st.divider()

st.caption(
    "InsightFlow AI • Version 1.0"
)

st.caption(
    "Built using Python, Pandas, Streamlit, Plotly and Scikit-learn"
)