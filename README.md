# Snowflake Dynamic Reporting App

This project is a Streamlit-based web application that connects to a Snowflake data warehouse, queries a table, and generates dynamic reports and charts based on user input.

## Features
- **Snowflake Login:** Credentials are read from `sandbox.env`.
- **Session-Cached Connection:** Reuses a single Snowflake session during the Streamlit session to avoid re-login on UI changes.
- **Table Query:** Fetches all columns from the default table (configurable in code).
- **Dynamic Reporting:** Select a group-by column and a value column, with default selections applied.
- **Charts:** Bar, Line, Area, and Pie (Pie requires `matplotlib`; the app falls back gracefully).
- **Interactive UI:** Powered by Streamlit for easy data exploration and visualization.

## Setup
1. Create and populate `sandbox.env` (keys are case-insensitive):
   ```sh
   # minimal for external browser auth (no password needed)
   SNOWFLAKE_ACCOUNT=your_account
   SNOWFLAKE_USER=your_username
   SNOWFLAKE_WAREHOUSE=your_warehouse
   SNOWFLAKE_AUTHENTICATOR=externalbrowser

   # optional if you use username/password auth
   # SNOWFLAKE_PASSWORD=your_password

   # optional database/schema defaults
   # SNOWFLAKE_DATABASE=YOUR_DB
   # SNOWFLAKE_SCHEMA=YOUR_SCHEMA
   ```

2. Create a virtual environment and install dependencies:
   ```sh
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

3. Run the Streamlit app:
   ```sh
   streamlit run main.py
   ```

4. Open the URL shown in the terminal (usually `http://localhost:8501`).

## Defaults and Behavior
- **Default table:** The query targets `ORDERS` (see `main.py`). Modify the SQL to change.
- **Default dropdowns:**
  - Group by defaults to `order_name` (if present).
  - Value column defaults to `booked_date` (if present).
- **Session caching:**
  - Connection is cached per Streamlit session to prevent repeated logins.
  - Loaded DataFrame is stored in session state to avoid re-querying on dropdown changes.

## Files
- `main.py`: Main application logic and Streamlit UI.
- `config.py`: Loads credentials, logs sanitized values, and provides a session-cached Snowflake connector.
- `requirements.txt`: Python dependencies.
- `.gitignore`: Ensures sensitive and unnecessary files are not tracked.

## Troubleshooting
- **Pie chart requires matplotlib:** If you select Pie and `matplotlib` is not installed, the app warns and falls back to a bar chart. Install with `pip install matplotlib` or use the provided `requirements.txt`.
- **SSO login (externalbrowser):** With `SNOWFLAKE_AUTHENTICATOR=externalbrowser`, your default browser will open to authenticate. Ensure you can open a browser from your environment.
- **Environment file keys:** Keys are case-insensitive. You may include lines with or without `export` (both formats are accepted).

## Security
- Your credentials are loaded from environment files and are not tracked by git (see `.gitignore`).

## Customization
- You can change the queried table or add more charts by editing `main.py`.

---

**Note:** This app is for demo and analytics purposes. Make sure to keep your credentials secure and do not share your environment files.