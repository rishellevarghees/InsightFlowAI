# InsightFlow AI — Supply Chain Intelligence Dashboard

An interactive supply chain analytics dashboard built with Streamlit that analyzes logistics data, predicts shipment delays with a Random Forest classifier, and visualizes operational KPIs, geospatial shipment activity, and delay patterns.

## Features

- **Live KPI tracking** — shipment volume, delay rate, average waiting time, average inventory, and on-time delivery percentage, computed directly from the loaded dataset.
- **Machine Learning-Based Delay Prediction (Random Forest Classifier)** — trains on the uploaded/loaded dataset, reports live model accuracy, and surfaces the top contributing features to delay.
- **Geospatial shipment tracking** — interactive map plotting live shipment locations by latitude/longitude, colored by shipment status.
- **Operational visualizations** — shipment status distribution, traffic condition breakdown, delay reason analysis, asset utilization, monthly shipment trend, and a correlation heatmap across numeric features.
- **Rule-based delay-risk simulator** — an interactive scenario tool where adjusting waiting time, inventory, and temperature sliders shows a simple threshold-based risk read. This is a standalone interactive widget, not connected to the trained ML model above it.
- **Automated insights summary** — a rules-based function that scans the dataset and surfaces plain-language observations (e.g., delay rate, most common delay reason, fleet utilization level).
- **CSV export** — download the cleaned/processed dataset directly from the dashboard.
- **CSV upload support** — analyze your own logistics dataset, or use the bundled sample dataset by default.

## Tech Stack

- **Python**
- **Streamlit** — dashboard framework
- **Pandas** — data cleaning and processing
- **Plotly Express** — interactive charts and geospatial visualization
- **Scikit-learn** — Random Forest Classifier for delay prediction

## Project Structure

```
InsightFlowAI/
├── app.py                  # Main Streamlit application
├── data/
│   └── smart_logistics_dataset.csv
├── utils/
│   ├── cleaner.py          # load_data() and clean_data()
│   ├── predictor.py        # train_model() — Random Forest delay prediction
│   └── ai.py                # generate_insights() — rule-based insight summaries
└── README.md
```

## Setup & Run Locally

```bash
# Clone the repository
git clone https://github.com/rishellevarghees/InsightFlowAI.git
cd InsightFlowAI

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

The app will be available at `http://localhost:8501`.

## Dataset

The dashboard expects a CSV with logistics/shipment-level records, including columns such as:

`Timestamp`, `Asset_ID`, `Latitude`, `Longitude`, `Inventory_Level`, `Shipment_Status`, `Temperature`, `Humidity`, `Traffic_Status`, `Waiting_Time`, `Logistics_Delay_Reason`, `Asset_Utilization`, `Demand_Forecast`, `Logistics_Delay` (target column).

A sample dataset is included under `data/`. You can also upload your own CSV with a matching schema directly from the sidebar.

## Known Limitations

- The delay-risk simulator uses a simple fixed threshold rule (`waiting_time > 45`), independent of the trained model — it's a scenario-exploration tool, not a live model inference.
- Model accuracy is computed live on whatever dataset is loaded and will vary depending on the data provided.

## Author

Rishelle Sarah Varghees — [GitHub](https://github.com/rishellevarghees)
