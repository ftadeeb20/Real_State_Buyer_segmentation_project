import pandas as pd
import streamlit as st

st.title("Buyer Segments Dashboard")

# Load the exported data
df = pd.read_csv("final_buyer_segmentation.csv")
df.columns = [str(c).strip().strip('"') for c in df.columns]

if len(df.columns) == 1 and "," in df.columns[0]:
    cols = [h.strip().strip('"') for h in df.columns[0].split(",")]
    data_rows = [[x.strip().strip('"') for x in r.split(",")] for r in df.iloc[:, 0].astype(str)]
    df = pd.DataFrame(data_rows, columns=cols)

df["Cluster"] = pd.to_numeric(df["Cluster"], errors="coerce")

st.header("Buyer Segmentation Overview")

# Display total clients
total_clients = len(df)
st.metric("Total Client Base", total_clients)

# Show cluster distribution
cluster_counts = df["Cluster"].value_counts().sort_index()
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
for col in encoded_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")
cluster_profile = df.groupby("Cluster")[encoded_cols].mean(numeric_only=True)
st.dataframe(cluster_profile)
client_type = st.sidebar.multiselect(
    "Select Client Type (1 = Company, 0 = Individual)", options=df["client_type_Company"].unique()
)
if client_type:
    df = df[df["client_type_Company"].isin(client_type)]

purpose = st.sidebar.multiselect(
    "Select Acquisition Purpose (1 = Home, 0 = Other)", options=df["acquisition_purpose_Home"].unique()
)
if purpose:
    df = df[df["acquisition_purpose_Home"].isin(purpose)]
st.subheader("Investor Behavior by Cluster")
purpose_df = df.groupby("Cluster")[
    ["acquisition_purpose_Home", "acquisition_purpose_Investment"]
].mean()
st.bar_chart(purpose_df)
st.subheader("Geographic Buyer Analysis")
country_cols = [col for col in df.columns if col.startswith("country_")]
if country_cols:
    for col in country_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)
    country_counts = df[country_cols].sum()
    country_counts.index = [c.replace("country_", "") for c in country_counts.index]
    st.bar_chart(country_counts)
else:
    st.write("Country data not available.")

st.subheader("Segment Insights Panel")
numeric_cols = df.select_dtypes(include=["number"]).columns
cluster_summary = df.groupby("Cluster")[numeric_cols].mean()
st.dataframe(cluster_summary, use_container_width=True)
