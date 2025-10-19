# Example: Connect to Snowflake and query a table
import pandas as pd
import streamlit as st
from config import settings, log_loaded_settings, connect_snowflake_cached


def get_order_data():
    if "orders_df" in st.session_state and st.session_state["orders_df"] is not None:
        return st.session_state["orders_df"]

    conn = connect_snowflake_cached(st.session_state)
    cs = conn.cursor()
    try:
        cs.execute("SELECT * FROM ORDERS LIMIT 10000")
        columns = [desc[0] for desc in cs.description]
        df = pd.DataFrame(cs.fetchall(), columns=columns)
        st.session_state["orders_df"] = df
        return df
    finally:
        cs.close()


# Log sanitized settings
log_loaded_settings()

# Streamlit UI
st.title("Snowflake Dynamic Data Viewer")
df = get_order_data()
st.write(df)

# Dynamic column selection
columns_list = list(df.columns)


def _find_index(options, target_name):
    target = str(target_name).lower()
    for i, col in enumerate(options):
        if str(col).lower() == target:
            return i
    return None


group_default_index = _find_index(columns_list, "order_name")
value_default_index = _find_index(columns_list, "booked_date")

group_col = st.selectbox(
    "Select column to group by", options=columns_list,
    index=(group_default_index if group_default_index is not None else 0)
)
value_col = st.selectbox(
    "Select column to aggregate/count", options=columns_list,
    index=(value_default_index if value_default_index is not None else 0)
)
chart_type = st.selectbox("Select chart type", options=[
    "Bar Chart", "Pie Chart", "Line Chart", "Area Chart"
])

if group_col and value_col:
    try:
        agg_df = df.groupby(group_col)[
            value_col].count().sort_values(ascending=False)
    except Exception:
        agg_df = df[group_col].value_counts()

    st.subheader(f"{chart_type} of {value_col} grouped by {group_col}")
    if chart_type == "Bar Chart":
        st.bar_chart(agg_df)
    elif chart_type == "Line Chart":
        st.line_chart(agg_df)
    elif chart_type == "Area Chart":
        st.area_chart(agg_df)
    elif chart_type == "Pie Chart":
        try:
            import matplotlib.pyplot as plt  # noqa: F401
            st.pyplot(agg_df.plot.pie(
                autopct='%1.1f%%', ylabel='').get_figure())
        except ImportError:
            st.warning(
                "matplotlib is not installed. Falling back to bar chart.")
            st.bar_chart(agg_df)
