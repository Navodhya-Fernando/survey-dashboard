# The Influence of Social Media on Academic Performance Dashboard

This project is a live Streamlit dashboard that visualizes survey responses stored in Google Sheets.

## Tech Stack

- Streamlit
- Plotly Express and Plotly Graph Objects
- Google Sheets API via gspread + google-auth
- streamlit-autorefresh
- python-dotenv

## Project Structure

```
social-media-dashboard/
├── app.py
├── config.py
├── requirements.txt
├── .env
├── .gitignore
├── assets/style.css
├── data/
│   ├── loader.py
│   └── processor.py
└── components/
		├── header.py
		├── sidebar.py
		├── kpi_cards.py
		├── demographics.py
		├── usage.py
		├── behaviour.py
		├── academic_impact.py
		└── screen_time_deep_dive.py
```

## Setup Guide

### 1. Create Google Cloud Project and Service Account

1. Open Google Cloud Console.
2. Create a new project.
3. Enable these APIs:
	 - Google Sheets API
	 - Google Drive API
4. Go to IAM & Admin -> Service Accounts.
5. Create a service account.
6. Open the service account and create a JSON key.
7. Download the key file and save it as credentials.json in the project root.

### 2. Share the Google Sheet

1. Open your target Google Sheet.
2. Copy the service account email from credentials.json (client_email).
3. Click Share on the Google Sheet.
4. Share it with that service account email as Viewer.

### 3. Configure Environment Variables

Create or edit .env:

```
SHEET_ID=your_google_sheet_id_here
```

How to get SHEET_ID:

- If your sheet URL is
	https://docs.google.com/spreadsheets/d/1AbCdEfGhIjKlMnOpQrStUvWxYz1234567890/edit#gid=0
- Then SHEET_ID is
	1AbCdEfGhIjKlMnOpQrStUvWxYz1234567890

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Dashboard

```bash
streamlit run app.py
```

## Notes

- The app auto-refreshes every 30 seconds.
- Data loading is cached with a TTL of 30 seconds.
- All sidebar filters apply globally to every chart and KPI.

