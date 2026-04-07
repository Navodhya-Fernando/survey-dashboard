import time

import streamlit as st
from streamlit_autorefresh import st_autorefresh

from components.academic_impact import render_academic_impact
from components.behaviour import render_behaviour
from components.demographics import render_demographics
from components.header import render_header
from components.kpi_cards import render_kpi_cards
from components.screen_time_deep_dive import render_screen_time_deep_dive
from components.sidebar import render_sidebar
from components.usage import render_usage
from config import REFRESH_INTERVAL
from data.loader import load_google_sheet_data
from data.processor import clean_survey_data


def load_css() -> None:
	with open("assets/style.css") as f:
		st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


def main() -> None:
	st.set_page_config(
		page_title="Social Media & Academic Dashboard",
		page_icon="📊",
		layout="wide",
		initial_sidebar_state="expanded",
	)

	load_css()

	st_autorefresh(interval=REFRESH_INTERVAL * 1000, key="dashboard_refresh")

	with st.spinner("Fetching latest survey data..."):
		raw_df = load_google_sheet_data()
		cleaned_df = clean_survey_data(raw_df)
		st.session_state["last_updated_epoch"] = time.time()

	last_updated_epoch = st.session_state.get("last_updated_epoch", time.time())
	st.markdown('<div class="main-content">', unsafe_allow_html=True)
	render_header(total_responses=len(cleaned_df), last_updated_epoch=last_updated_epoch)

	filtered_df = render_sidebar(cleaned_df)

	if cleaned_df.empty:
		st.warning("No data is available. Check Google Sheets connection, SHEET_ID, and sheet permissions.")
		st.markdown("</div>", unsafe_allow_html=True)
		return

	if filtered_df.empty:
		st.info("No records match your current filters. Adjust filters to continue.")

	render_kpi_cards(filtered_df)
	st.markdown('<div class="section-gap"></div>', unsafe_allow_html=True)

	render_demographics(filtered_df)
	st.markdown('<div class="section-gap"></div>', unsafe_allow_html=True)
	render_usage(filtered_df)
	st.markdown('<div class="section-gap"></div>', unsafe_allow_html=True)
	render_behaviour(filtered_df)
	st.markdown('<div class="section-gap"></div>', unsafe_allow_html=True)
	render_academic_impact(filtered_df)
	st.markdown('<div class="section-gap"></div>', unsafe_allow_html=True)
	render_screen_time_deep_dive(filtered_df)
	st.markdown("</div>", unsafe_allow_html=True)


if __name__ == "__main__":
	main()

