import pandas as pd
import streamlit as st

st.title("Buyer Segments Dashboard")

# Read the uploaded Excel file
data = pd.read_csv("final_buyer_segmentation.csv")

st.header("Buyer Segmentation Overview")

# Display total clients
total_clients = len(data)
st.metric("Total Client Base", total_clients)

# Show cluster distribution
cluster_counts = data["Cluster"].value_counts().sort_index()
st.subheader("Client Distribution Across Clusters")
st.bar_chart(cluster_counts)

# Display segment profiles
st.subheader("Segment Characteristics")
encoded_cols = [
    "client_type_Company",
    "client_type_Individual",
    "acquisition_purpose_Home",
    "acquisition_purpose_Investment",
]
cluster_profile = data.groupby("Cluster")[encoded_cols].mean()
st.dataframe(cluster_profile)
