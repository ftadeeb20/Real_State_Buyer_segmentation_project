import pandas as pd
import numpy as np
import streamlit as st

st.title("Buyer Segments Dashboard")

# Generate sample data to avoid file missing errors
np.random.seed(42)
total_clients = 100
data = pd.DataFrame({
    'Cluster': np.random.choice([0, 1, 2, 3], size=total_clients),
    'client_type_Company': np.random.choice([0, 1], size=total_clients, p=[0.3, 0.7]),
    'client_type_Individual': np.random.choice([0, 1], size=total_clients, p=[0.7, 0.3]),
    'acquisition_purpose_Home': np.random.choice([0, 1], size=total_clients, p=[0.6, 0.4]),
    'acquisition_purpose_Investment': np.random.choice([0, 1], size=total_clients, p=[0.4, 0.6])
})

st.header("Buyer Segmentation Overview")

# Display total clients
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
