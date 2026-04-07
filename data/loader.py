import pandas as pd
import streamlit as st
import gspread
from google.oauth2.service_account import Credentials
from config import REFRESH_INTERVAL, SHEET_ID, SHEET_NAME

@st.cache_data(ttl=REFRESH_INTERVAL)
def load_google_sheet_data() -> pd.DataFrame:
    if not SHEET_ID:
        st.error("SHEET_ID is missing.")
        return pd.DataFrame()

    scopes = [
        "https://www.googleapis.com/auth/spreadsheets.readonly",
        "https://www.googleapis.com/auth/drive.readonly",
    ]

    try:
        # Pulling directly from st.secrets instead of a file
        secret_info = st.secrets["gcp_service_account"]
        credentials = Credentials.from_service_account_info(secret_info, scopes=scopes)
        
        client = gspread.authorize(credentials)
        worksheet = client.open_by_key(SHEET_ID).worksheet(SHEET_NAME)
        records = worksheet.get_all_records()
        return pd.DataFrame(records)
        
    except KeyError:
        st.error("Secrets not found. Check your .streamlit/secrets.toml or Streamlit Cloud settings.")
    except Exception as exc:
        st.error(f"Unable to connect to Google Sheets: {exc}")

    return pd.DataFrame()