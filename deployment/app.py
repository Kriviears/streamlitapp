import streamlit as st
import pandas as pd
import requests

import plotly.express as px

st.set_page_config(page_title="Sales Dashboard", layout="wide")

@st.cache_data
def load_data():
    url = "https://powerbidocs.com/wp-content/uploads/2019/11/Global-Superstore.csv"
    df = pd.read_csv(url, encoding="latin1")
    return df

df = load_data()

df["Order Date"] = pd.to_datetime(df["Order Date"], format="%m/%d/%Y", errors='coerce')
df = df.dropna(subset=['Order Date'])

df['Year'] = df["Order Date"].dt.year.astype(str)

st.sidebar.header("Filters")
year = st.sidebar.selectbox("Select Year", sorted(df['Year'].unique()))
region = st.sidebar.multiselect("Select Region", df['Region'].unique(), default = df['Region'].unique())

filtered_df = df[
    (df['Year'] == year) &
    (df['Region'].isin(region)) 
]

total_sales = int(filtered_df['Sales'].sum())
total_profit = int(filtered_df['Profit'].sum())
total_customers = filtered_df['Customer ID'].nunique()

st.title(f"Sales DashBoard -- {year}")

kpi1, kpi2, kpi3 = st.columns(3)
kpi1.metric("Total Sales:", f"${total_sales:,.2f}")
kpi2.metric("Total Profit:", f"${total_profit:,.2f}")
kpi3.metric("Unique Customers:", f"{total_customers:,}")

st.markdown("-------------")

col1, col2 = st.columns(2)

with col1:
    sales_trend = (
        filtered_df
        .groupby(filtered_df["Order Date"]
        .dt.to_period("M"))["Sales"]
        .sum()
        .reset_index()
    )
    sales_trend['Order Date'] = sales_trend["Order Date"].dt.to_timestamp()
    fig = px.line(sales_trend, x="Order Date", y="Sales", title="Monthly Sales Trend")
    st.plotly_chart(fig, use_container_width=True)

with col2:
    top_products = (
        filtered_df
        .groupby("Product Name")["Sales"]
        .sum()
        .nlargest(5)
        .reset_index()
    )
    fig = px.line(top_products, x="Sales", y="Product Name", orientation="h", title="Top 5 products")
    st.plotly_chart(fig, use_container_width=True)


# st.title("To-Do List")
 
# if "tasks" not in st.session_state:
#     st.session_state.tasks = []
 
# with st.form("task_form"):
#     task = st.text_input("New Task")
#     add = st.form_submit_button("Add Task")
 
# if add and task:
#     st.session_state.tasks.append(task)
 
# for i, t in enumerate(st.session_state.tasks):
#     col1, col2 = st.columns([4,1])
#     col1.write(t)
#     if col2.button("X", key=f"del_{i}"):
#         st.session_state.tasks.pop(i)
#         st.rerun()

# @st.cache_data
# def load_data():
#     url ="https://people.sc.fsu.edu/~jburkardt/data/csv/airtravel.csv"
#     return pd.read_csv(url)

# df = load_data()

# st.write(df.head())


# st.title("Simple chat app")

# if "messages" not in st.session_state:
#     st.session_state.messages = []

# with st.form("chat_form"):
#     msg = st.text_input("Enter a message:")
#     send = st.form_submit_button("Send")

# if send and msg:
#     st.session_state.messages.append(msg)

# st.subheader("Chat history")
# for i, m in enumerate(st.session_state.messages, 1):
#     st.write(f"{i}. {m}")

# st.write(st.session_state)

# import yfinance as yf

# st.title("Stock Price Viewer")

# ticker = st.text_input("Enter a stock ticker abbrieviation: ")

# if st.button("Get Data"):
#     stock = yf.Ticker(ticker)
#     df = stock.history(period="1mo")
    
#     st.write(stock.info["shortName"])

#     st.line_chart(df["Close"])

#     csv = df.to_csv().encode("utf-8")
#     st.download_button(
#         label="Download stock data",
#         data=csv,
#         file_name=f"{ticker}_data.csv",
#         mime="text/csv"
#     )

# upload_file = st.file_uploader("Choose a CSV file", type=["csv", "xlsx"])
# if upload_file is not None:
#     if upload_file.name.endswith("csv"):
#         df = pd.read_csv(upload_file)
#     else:
#         df = pd.read_excel(upload_file)
#     st.write(df)



# chart_data = pd.DataFrame(np.random.randn(20,3), columns = ["A", "B", "C"])

# st.header("Random data charts")
# st.line_chart(chart_data)
# st.area_chart(chart_data)
# st.bar_chart(chart_data)

# fig, ax = plt.subplots()

# ax.plot([1,2,3,4], [10,20,30,25])

# ax.set_title("Matplot lib line chart")

# st.pyplot(fig)

# df = pd.DataFrame({
#     "Fruit": ["Apple", "Banana", "Orange", "Apple", "Banana", "Orange"],
#     "Amount": [4,1,2,2,4,5],
#     "City": ["NY", "NY", "NY", "LA", "LA", "ATL"]
# })

# fig = px.bar(df, x="Fruit", y="Amount", color="City", barmode="group")
# st.plotly_chart(fig)

# df = pd.DataFrame({
#     'x': range(1,11),
#     'y': [x**2 for x in range(1,11)]
# })

# chart = alt.Chart(df).mark_line().encode(x='x', y='y')

# st.altair_chart(chart, use_container_width=True)

# st.title("Covid-19 Cases dashboard")

# @st.cache_data
# def load_data():
#     url = "https://disease.sh/v3/covid-19/historical/all?lastdays=all"
#     response = requests.get(url)
#     data = response.json()
#     df = pd.DataFrame({
#         "date": list(data["cases"].keys()),
#         "cases": list(data["cases"].values()),
#         "deaths": list(data["deaths"].values()),
#         "recovered": list(data["recovered"].values())
#     })
#     return df

# df = load_data()

# fig = px.line(df, x="date", y=["cases", "deaths", "recovered"], title="Clobal Covid-19 cases over time")

# st.plotly_chart(fig, use_container_width=True)