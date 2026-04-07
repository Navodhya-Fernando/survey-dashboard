import pandas as pd
import streamlit as st


YEAR_LEVEL_OPTIONS = [
	"All",
	"Certificate Level",
	"Advance Diploma Level ( 1st Year )",
	"Higher National Diploma Level ( 2nd Year )",
	"Degree ( 3rd Year )",
]

DEGREE_OPTIONS = [
	"All",
	"School of Computing",
	"School of Business",
	"School of Engineering",
	"School of Language",
	"School of Design",
	"School of Humanities",
	"Business Analytics Centre",
	"Productivity and Quality Centre",
]

SOCIAL_TIME_OPTIONS = [
	"All",
	"Less than 1 hour",
	"1 - 3 hours",
	"3 - 5 hours",
	"5 - 7 hours",
	"More than 7 hours",
]


def _reset_sidebar_state() -> None:
	st.session_state["gender_filter"] = ["Male", "Female"]
	st.session_state["year_filter"] = "All"
	st.session_state["degree_filter"] = "All"
	st.session_state["sm_time_filter"] = "All"
	st.session_state.pop("age_filter", None)


def render_sidebar(df: pd.DataFrame) -> pd.DataFrame:
	if df is None or df.empty:
		st.sidebar.info("No data available to filter.")
		return df

	if "gender_filter" not in st.session_state:
		_reset_sidebar_state()

	st.sidebar.markdown('<div class="sidebar-logo">📊 SocialSense</div>', unsafe_allow_html=True)
	st.sidebar.markdown('<div class="sidebar-divider"></div>', unsafe_allow_html=True)
	st.sidebar.markdown('<p class="filter-label">Demographics</p>', unsafe_allow_html=True)

	genders = st.sidebar.multiselect(
		"Gender",
		options=["Male", "Female"],
		key="gender_filter",
	)

	min_age = int(df["age"].min()) if "age" in df.columns else 0
	max_age = int(df["age"].max()) if "age" in df.columns else 100
	if "age_filter" not in st.session_state:
		st.session_state["age_filter"] = (min_age, max_age)

	age_range = st.sidebar.slider(
		"Age range",
		min_value=min_age,
		max_value=max_age,
		value=st.session_state["age_filter"],
		key="age_filter",
	)

	year_level = st.sidebar.selectbox("Year/Level", YEAR_LEVEL_OPTIONS, key="year_filter")
	degree_program = st.sidebar.selectbox("Degree Program", DEGREE_OPTIONS, key="degree_filter")
	st.sidebar.markdown('<p class="filter-label">Usage</p>', unsafe_allow_html=True)
	social_time = st.sidebar.selectbox(
		"Daily Social Media Time",
		SOCIAL_TIME_OPTIONS,
		key="sm_time_filter",
	)

	if st.sidebar.button("Reset Filters"):
		_reset_sidebar_state()
		st.rerun()

	filtered = df.copy()

	if "gender" in filtered.columns and genders:
		filtered = filtered[filtered["gender"].isin(genders)]

	if "age" in filtered.columns:
		filtered = filtered[(filtered["age"] >= age_range[0]) & (filtered["age"] <= age_range[1])]

	if "year_level" in filtered.columns and year_level != "All":
		filtered = filtered[filtered["year_level"] == year_level]

	if "degree_program" in filtered.columns and degree_program != "All":
		filtered = filtered[filtered["degree_program"] == degree_program]

	if "social_media_time_daily" in filtered.columns and social_time != "All":
		filtered = filtered[filtered["social_media_time_daily"] == social_time]

	return filtered.reset_index(drop=True)

