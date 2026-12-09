import pandas as pd
import streamlit as st

st.title("Buyer Segments Dashboard")

# Read the uploaded CSV file
data = pd.read_csv("final_buyer_segmentation.csv")
data.columns = data.columns.str.strip()

if len(data.columns) == 1 and "," in data.columns[0]:
    headers = [h.strip().strip('"') for h in data.columns[0].split(",")]
    rows = [
        [c.strip().strip('"') for c in r.split(",")]
        for r in data.iloc[:, 0].astype(str)
    ]
    data = pd.DataFrame(rows, columns=headers)

if "Cluster" in data.columns:
    data["Cluster"] = pd.to_numeric(data["Cluster"], errors="coerce")

st.header("Buyer Segmentation Overview")

# Display total clients
total_clients = len(data)
st.metric("Total Client Base", total_clients)

# Show cluster distribution
Cluster_counts = data["Cluster"].value_counts().sort_index()
st.subheader("Client Distribution Across Clusters")
st.bar_chart(Cluster_counts)

# Display segment profiles
st.subheader("Segment Characteristics")
encoded_cols = [
    "client_type_Company",
    "client_type_Individual",
    "acquisition_purpose_Home",
    "acquisition_purpose_Investment",
]
available_cols = [col for col in encoded_cols if col in data.columns]

for col in available_cols:
    data[col] = pd.to_numeric(data[col], errors="coerce")

Cluster_profile = data.groupby("Cluster")[available_cols].mean(numeric_only=True)
st.dataframe(Cluster_profile)
