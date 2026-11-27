
import streamlit as st
from stock import stocks
from portfolio import calculate_investment

st.set_page_config(
    page_title="Stock Portfolio Tracker",
    page_icon="📈"
)

st.title("📈 Stock Portfolio Tracker")

st.write("Calculate your total stock investment.")

if "holdings" not in st.session_state:
    st.session_state.holdings = []

name = st.selectbox(
    "Select Stock",
    list(stocks.keys())
)

quantity = st.number_input(
    "Enter Quantity",
    min_value=1,
    step=1
)

if st.button("Add Stock"):

    price = stocks[name]

    investment = calculate_investment(
        price, quantity
    )

    st.session_state.holdings.append({
        "Stock": name,
        "Price": price,
        "Quantity": quantity,
        "Investment": investment
    })

if st.session_state.holdings:

    st.subheader("Your Portfolio")

    st.table(st.session_state.holdings)

    total = sum(
        item["Investment"]
        for item in st.session_state.holdings
    )

    st.metric("Total Investment", total)

    report = "STOCK PORTFOLIO REPORT\n"

    for item in st.session_state.holdings:
        report += str(item) + "\n"

    report += "\nTotal Investment: " + str(total)

    st.download_button(
        "Download Portfolio Report",
        report,
        file_name="portfolio.txt"
    )
