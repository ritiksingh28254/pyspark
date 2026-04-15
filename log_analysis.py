from pyspark.sql import SparkSession
from pyspark.sql.functions import col, to_timestamp, hour, avg

# Start Spark
spark = SparkSession.builder.appName("Log Analytics Project").getOrCreate()

print("Starting PySpark Job...")

# ---------------- LOG DATA ---------------- #
# Load logs data
st.header("📌 E-Commerce Business Insights")

top_endpoints = pd.read_csv("top_endpoints.csv")
requests_per_hour = pd.read_csv("requests_per_hour.csv")
avg_response = pd.read_csv("avg_response.csv")

# Rename endpoints for better readability
endpoint_mapping = {
    "/homepage": "Homepage Visits",
    "/view_products": "Product Views",
    "/add_to_cart": "Add to Cart",
    "/place_order": "Order Placement",
    "/user_login": "User Login"
}

top_endpoints["endpoint"] = top_endpoints["endpoint"].map(endpoint_mapping)
avg_response["endpoint"] = avg_response["endpoint"].map(endpoint_mapping)

# 📊 User Activity
st.subheader("🛒 User Activity (Top Actions)")
st.bar_chart(top_endpoints.set_index("endpoint"))

# 📈 Traffic Trend
st.subheader("⏱ Traffic Trend (Hourly Requests)")
st.bar_chart(requests_per_hour.set_index("hour"))

# ⚡ System Performance
st.subheader("⚡ System Performance (Avg Response Time)")
st.bar_chart(avg_response.set_index("endpoint"))
# ---------------- EMPLOYEE DATA ---------------- #
# Load employee data
emp_df = spark.read.csv("employees.csv", header=True, inferSchema=True)

# Department-wise avg salary
dept_salary = emp_df.groupBy("department") \
    .agg(avg("salary").alias("avg_salary"))

# Employees per city
emp_city = emp_df.groupBy("city").count()

# Top salaries
top_salary = emp_df.orderBy(col("salary").desc())

# Save employee outputs
dept_salary.toPandas().to_csv("dept_salary.csv", index=False)
emp_city.toPandas().to_csv("emp_city.csv", index=False)
top_salary.toPandas().to_csv("top_salary.csv", index=False)

print("All files saved successfully!")

# Stop Spark
spark.stop()