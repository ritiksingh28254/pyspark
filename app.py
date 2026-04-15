import streamlit as st
import pandas as pd

st.title("📊 Data Analytics Dashboard")

# ---------------- LOG DATA ---------------- #
st.header("📌 Business")

top_endpoints = pd.read_csv("top_endpoints.csv")
requests_per_hour = pd.read_csv("requests_per_hour.csv")
avg_response = pd.read_csv("avg_response.csv")

st.subheader("Top Endpoints")
st.bar_chart(top_endpoints.set_index("endpoint"))

st.subheader("Requests per Hour")
st.bar_chart(requests_per_hour.set_index("hour"))

st.subheader("Average Response Time")
st.bar_chart(avg_response.set_index("endpoint"))

# ---------------- EMPLOYEE DATA ---------------- #
st.header("👨‍💼 Employee Analytics")

dept_salary = pd.read_csv("dept_salary.csv")
emp_city = pd.read_csv("emp_city.csv")
top_salary = pd.read_csv("top_salary.csv")

st.subheader("Average Salary by Department")
st.bar_chart(dept_salary.set_index("department"))

st.subheader("Employees per City")
st.bar_chart(emp_city.set_index("city"))

st.subheader("Top Paid Employees")
st.dataframe(top_salary)