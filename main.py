# Example: Connect to Snowflake and query a table

import pandas as pd
import streamlit as st
import snowflake.connector
from config import settings, log_loaded_settings

log_loaded_settings()


def get_order_data():
    connect_kwargs = {
        "user": settings.snowflake_user,
        "account": settings.snowflake_account,
    }
    if settings.snowflake_password:
        connect_kwargs["password"] = settings.snowflake_password
    if settings.snowflake_authenticator:
        connect_kwargs["authenticator"] = settings.snowflake_authenticator
    if settings.snowflake_warehouse:
        connect_kwargs["warehouse"] = settings.snowflake_warehouse
    if settings.snowflake_database:
        connect_kwargs["database"] = settings.snowflake_database
    if settings.snowflake_schema:
        connect_kwargs["schema"] = settings.snowflake_schema

    ctx = snowflake.connector.connect(**connect_kwargs)
    cs = ctx.cursor()
    try:
        cs.execute("SELECT * FROM PRODUCTS LIMIT 10000")
        columns = [desc[0] for desc in cs.description]
        df = pd.DataFrame(cs.fetchall(), columns=columns)
        return df
    finally:
        cs.close()
        ctx.close()


st.title("Snowflake Dynamic Data Viewer")
df = get_order_data()
st.write(df)

# Dynamic column selection
group_col = st.selectbox("Select column to group by", options=df.columns)
value_col = st.selectbox(
    "Select column to aggregate/count", options=df.columns)
chart_type = st.selectbox("Select chart type", options=[
                          "Bar Chart", "Pie Chart"])

if group_col and value_col:
    try:
        agg_df = df.groupby(group_col)[
            value_col].count().sort_values(ascending=False)
    except Exception:
        agg_df = df[group_col].value_counts()

    st.subheader(f"{chart_type} of {value_col} grouped by {group_col}")
    if chart_type == "Bar Chart":
        st.bar_chart(agg_df)
    elif chart_type == "Pie Chart":
        try:
            import matplotlib.pyplot as plt  # noqa: F401
            st.pyplot(agg_df.plot.pie(
                autopct='%1.1f%%', ylabel='').get_figure())
        except ImportError:
            st.warning(
                "matplotlib is not installed. Falling back to bar chart.")
            st.bar_chart(agg_df)
