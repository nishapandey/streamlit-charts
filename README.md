# Snowflake Dynamic Reporting App

This project is a Streamlit-based web application that connects to a Snowflake data warehouse, queries a table, and generates dynamic reports and charts based on user input.

## Features
- **Snowflake Login:** Uses credentials from a `.env` or `sandbox.env` file to securely log into your Snowflake account.
- **Table Query:** Fetches all columns from the table (or any table you specify in the code).
- **Dynamic Reporting:** Lets users select columns to group and aggregate, and choose between bar chart or pie chart visualizations.
- **Interactive UI:** Powered by Streamlit for easy data exploration and visualization.

## Usage
1. Configure your Snowflake credentials in `sandbox.env`.
2. Install dependencies:
   ```sh
   ./startup.sh
   ```
3. Access the app in your browser at the Streamlit URL shown in the terminal.

## Files
- `main.py`: Main application logic and Streamlit UI.
- `config.py`: Loads and logs Snowflake credentials.
- `requirements.txt`: Python dependencies.
- `startup.sh`: Script to set up the environment and run the app.
- `.gitignore`: Ensures sensitive and unnecessary files are not tracked.

## Security
- Your credentials are loaded from environment files and are not tracked by git (see `.gitignore`).

## Customization
- You can change the queried table or add more charts by editing `main.py`.

---

**Note:** This app is for demo and analytics purposes. Make sure to keep your credentials secure and do not share your environment files.