"""
====================================================
Project : Marketing Campaign Analytics Dashboard
File    : app.py
Purpose : Streamlit dashboard to explore customer
          segments, spending patterns and campaign
          responses.
====================================================

HOW TO RUN THIS APP
--------------------
1. Install the requirements (only need to do this once):
       pip install -r requirements.txt

2. Make sure "marketing_campaign_segmented.csv" is in the
   SAME folder as this app.py file.

3. Run the app from your terminal:
       streamlit run app.py

4. It will open automatically in your browser.
"""

import pandas as pd
import plotly.express as px
import streamlit as st

# ==========================================
# STEP 0 : PAGE SETTINGS
# ==========================================
# This must be the very first Streamlit command in the file.
st.set_page_config(
    page_title="Marketing Campaign Analytics",
    page_icon="📊",
    layout="wide"
)


# ==========================================
# STEP 1 : LOAD DATA
# ==========================================
# @st.cache_data means: only read the CSV once and re-use it,
# instead of reading it again every time the user clicks something.
@st.cache_data
def load_data():
    df = pd.read_csv("marketing_campaign_segmented.csv")
    df["Dt_Customer"] = pd.to_datetime(df["Dt_Customer"])
    return df


df = load_data()


# ==========================================
# STEP 2 : SIDEBAR FILTERS
# ==========================================
# These filters let the user narrow down the data.
# Whatever they pick is stored in "filtered_df" and used
# by every chart below.

st.sidebar.header("🔎 Filters")

country_filter = st.sidebar.multiselect(
    "Country",
    options=sorted(df["Country"].unique()),
    default=sorted(df["Country"].unique())
)

education_filter = st.sidebar.multiselect(
    "Education",
    options=sorted(df["Education"].unique()),
    default=sorted(df["Education"].unique())
)

marital_filter = st.sidebar.multiselect(
    "Marital Status",
    options=sorted(df["Marital_Status"].unique()),
    default=sorted(df["Marital_Status"].unique())
)

age_group_filter = st.sidebar.multiselect(
    "Age Group",
    options=sorted(df["Age_Group"].unique()),
    default=sorted(df["Age_Group"].unique())
)

income_group_filter = st.sidebar.multiselect(
    "Income Group",
    options=sorted(df["Income_Group"].unique()),
    default=sorted(df["Income_Group"].unique())
)

# Apply all filters at once
filtered_df = df[
    (df["Country"].isin(country_filter)) &
    (df["Education"].isin(education_filter)) &
    (df["Marital_Status"].isin(marital_filter)) &
    (df["Age_Group"].isin(age_group_filter)) &
    (df["Income_Group"].isin(income_group_filter))
]

st.sidebar.markdown(f"**Showing {len(filtered_df):,} of {len(df):,} customers**")


# ==========================================
# STEP 3 : TITLE
# ==========================================
st.title("📊 Marketing Campaign Analytics Dashboard")
st.caption("Explore customer segments, spending patterns and campaign performance.")

# Stop early with a friendly message if filters remove all rows
if filtered_df.empty:
    st.warning("No data matches the selected filters. Please widen your filter selection.")
    st.stop()


# ==========================================
# STEP 4 : TOP KPI CARDS
# ==========================================
st.subheader("Key Metrics")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Customers", f"{len(filtered_df):,}")
col2.metric("Avg. Income", f"₹{filtered_df['Income'].mean():,.0f}")
col3.metric("Avg. Total Spend", f"₹{filtered_df['Total_Spend'].mean():,.0f}")
col4.metric("Avg. Purchases", f"{filtered_df['Total_Purchases'].mean():.1f}")
response_rate = filtered_df["Response"].mean() * 100
col5.metric("Response Rate", f"{response_rate:.1f}%")

st.divider()


# ==========================================
# STEP 5 : CAMPAIGN RESPONSE ANALYSIS
# ==========================================
st.subheader("📣 Which segments respond best to campaigns?")

tab1, tab2, tab3 = st.tabs(["By Age Group", "By Income Group", "By Country"])

with tab1:
    resp_age = filtered_df.groupby("Age_Group")["Response"].mean().reset_index()
    resp_age["Response"] = resp_age["Response"] * 100
    fig = px.bar(resp_age, x="Age_Group", y="Response",
                 labels={"Response": "Response Rate (%)"},
                 title="Response Rate by Age Group", text_auto=".1f")
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    resp_income = filtered_df.groupby("Income_Group")["Response"].mean().reset_index()
    resp_income["Response"] = resp_income["Response"] * 100
    fig = px.bar(resp_income, x="Income_Group", y="Response",
                 labels={"Response": "Response Rate (%)"},
                 title="Response Rate by Income Group", text_auto=".1f")
    st.plotly_chart(fig, use_container_width=True)

with tab3:
    resp_country = filtered_df.groupby("Country")["Response"].mean().reset_index()
    resp_country["Response"] = resp_country["Response"] * 100
    fig = px.bar(resp_country, x="Country", y="Response",
                 labels={"Response": "Response Rate (%)"},
                 title="Response Rate by Country", text_auto=".1f")
    st.plotly_chart(fig, use_container_width=True)

# Per-campaign acceptance rate (AcceptedCmp1-5 + final Response)
st.markdown("**Acceptance rate per individual campaign**")
campaign_cols = ["AcceptedCmp1", "AcceptedCmp2", "AcceptedCmp3",
                  "AcceptedCmp4", "AcceptedCmp5", "Response"]
campaign_rates = (filtered_df[campaign_cols].mean() * 100).reset_index()
campaign_rates.columns = ["Campaign", "Acceptance Rate (%)"]
fig = px.bar(campaign_rates, x="Campaign", y="Acceptance Rate (%)",
             title="Acceptance Rate per Campaign", text_auto=".1f")
st.plotly_chart(fig, use_container_width=True)

st.divider()


# ==========================================
# STEP 6 : SPENDING PATTERNS
# ==========================================
st.subheader("🛒 How does spending vary across products and demographics?")

product_cols = ["MntWines", "MntFruits", "MntMeatProducts",
                 "MntFishProducts", "MntSweetProducts", "MntGoldProds"]

group_by_option = st.selectbox(
    "Group product spending by:",
    options=["Age_Group", "Income_Group", "Marital_Status", "Country"]
)

spend_by_group = filtered_df.groupby(group_by_option)[product_cols].mean().reset_index()
spend_by_group_melted = spend_by_group.melt(
    id_vars=group_by_option, var_name="Product", value_name="Avg Spend"
)

fig = px.bar(spend_by_group_melted, x=group_by_option, y="Avg Spend",
             color="Product", barmode="group",
             title=f"Average Product Spend by {group_by_option}")
st.plotly_chart(fig, use_container_width=True)

# Income vs Total Spend scatter
fig = px.scatter(filtered_df, x="Income", y="Total_Spend",
                  color="Age_Group", opacity=0.5,
                  title="Income vs Total Spend")
st.plotly_chart(fig, use_container_width=True)

st.divider()


# ==========================================
# STEP 7 : CHANNEL USAGE
# ==========================================
st.subheader("🛍️ Which channels do high-value customers use most?")

channel_cols = ["NumWebPurchases", "NumCatalogPurchases",
                 "NumStorePurchases", "NumDealsPurchases"]

# High-value customers = High_Spender segment (already computed in the data)
high_value_avg = filtered_df[filtered_df["High_Spender"] == "Yes"][channel_cols].mean()
all_avg = filtered_df[channel_cols].mean()

channel_compare = pd.DataFrame({
    "Channel": channel_cols,
    "High-Value Customers": high_value_avg.values,
    "All Customers": all_avg.values
}).melt(id_vars="Channel", var_name="Group", value_name="Avg Purchases")

fig = px.bar(channel_compare, x="Channel", y="Avg Purchases", color="Group",
             barmode="group", title="Channel Usage: High-Value vs All Customers")
st.plotly_chart(fig, use_container_width=True)

# Website visits vs Response
fig = px.box(filtered_df, x="Response", y="NumWebVisitsMonth",
             title="Website Visits per Month vs Campaign Response",
             labels={"Response": "Response (0 = No, 1 = Yes)"})
st.plotly_chart(fig, use_container_width=True)

st.divider()


# ==========================================
# STEP 8 : UNDER-SERVED SEGMENTS
# ==========================================
st.subheader("⚠️ Under-served segments (low spend, high visits, low response)")

underserved = filtered_df[
    (filtered_df["Spend_Category"] == "Low Spender") &
    (filtered_df["NumWebVisitsMonth"] > filtered_df["NumWebVisitsMonth"].median()) &
    (filtered_df["Response"] == 0)
]

st.write(f"Found **{len(underserved):,}** under-served customers "
         f"({len(underserved) / len(filtered_df) * 100:.1f}% of the filtered data).")

st.dataframe(
    underserved[["ID", "Age", "Income", "Total_Spend", "NumWebVisitsMonth",
                 "Country", "Education", "Marital_Status"]].head(20),
    use_container_width=True
)

st.divider()


# ==========================================
# STEP 9 : IDEAL TARGET CUSTOMER PROFILE
# ==========================================
st.subheader("🎯 Ideal target customer profile (based on responders)")

responders = filtered_df[filtered_df["Response"] == 1]

col1, col2, col3, col4 = st.columns(4)
col1.metric("Avg. Age", f"{responders['Age'].mean():.0f}")
col2.metric("Avg. Income", f"₹{responders['Income'].mean():,.0f}")
col3.metric("Avg. Children", f"{responders['Children'].mean():.1f}")
col4.metric("Most Common Country", responders["Country"].mode()[0])

col1, col2 = st.columns(2)
with col1:
    fig = px.pie(responders, names="Income_Group", title="Responders by Income Group")
    st.plotly_chart(fig, use_container_width=True)
with col2:
    fig = px.pie(responders, names="Age_Group", title="Responders by Age Group")
    st.plotly_chart(fig, use_container_width=True)

st.divider()


# ==========================================
# STEP 10 : RAW DATA (OPTIONAL VIEW)
# ==========================================
with st.expander("🔍 View filtered raw data"):
    st.dataframe(filtered_df, use_container_width=True)
    st.download_button(
        "Download filtered data as CSV",
        data=filtered_df.to_csv(index=False).encode("utf-8"),
        file_name="filtered_marketing_data.csv",
        mime="text/csv"
    )
