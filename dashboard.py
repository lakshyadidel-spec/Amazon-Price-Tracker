import streamlit as st
import pandas as pd

# PAGE SETUP 
st.set_page_config(page_title="Market Pulse Tracker", layout="wide")

st.title("Amazon Price Tracker Dashboard")
st.write("Live tracking of product prices from your Python Bot.")

# LOAD DATA
try:
    
    df = pd.read_csv("price_history.csv")

    # CLEANING DATA
    df['Price'] = df['Price'].astype(str).str.replace('₹', '').str.replace(',', '').str.replace('â,¹', '')
    df = df[df['Price'] != 'NA']
    df['Price'] = pd.to_numeric(df['Price'])

    # SHOW METRICS
    product_list = df['Product Name'].unique()
    selected_product = st.selectbox("Select a Product to View:", product_list)

    # Show data of selected products only
    filtered_df = df[df['Product Name'] == selected_product]

    # Latest Price 
    latest_price = filtered_df.iloc[-1]['Price']
    lowest_price = filtered_df['Price'].min()
    highest_price = filtered_df['Price'].max()

    # Create cards
    col1, col2, col3 = st.columns(3)
    col1.metric("Current Price", f"₹{latest_price}")
    col2.metric("Lowest Recorded", f"₹{lowest_price}")
    col3.metric("Highest Recorded", f"₹{highest_price}")

    # THE GRAPH 
    st.subheader("Price History Chart")
    st.line_chart(filtered_df.set_index("Date")['Price'])

    st.write("### Raw Data Log")
    st.dataframe(filtered_df)

except FileNotFoundError:
    st.error("❌ 'price_history.csv' file not found! run 'main.py' first.")
except Exception as e:
    st.error(f"❌ Error: {e}")