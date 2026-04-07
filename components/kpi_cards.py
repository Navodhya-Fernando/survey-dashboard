import pandas as pd
import streamlit as st


def _safe_mode(series: pd.Series) -> str:
	if series.empty:
		return "N/A"
	mode_values = series.mode(dropna=True)
	if mode_values.empty:
		return "N/A"
	return str(mode_values.iloc[0])


def _negative_impact_percentage(df: pd.DataFrame) -> float:
	if "perceived_impact" not in df.columns or df.empty:
		return 0.0

	impact_series = df["perceived_impact"].astype(str).str.lower()
	negative_mask = impact_series.str.contains("negative|negatively|worse|adverse", regex=True)
	return round((negative_mask.sum() / len(df)) * 100, 1)


def render_kpi_cards(df: pd.DataFrame) -> None:
	total_responses = len(df)
	most_common_usage = _safe_mode(df.get("social_media_time_daily", pd.Series(dtype="object")))
	negative_pct = _negative_impact_percentage(df)
	common_distraction = _safe_mode(df.get("distraction_level", pd.Series(dtype="object")))

	st.markdown('<div class="section-header">Key Performance Indicators</div>', unsafe_allow_html=True)
	cols = st.columns(4)

	cards = [
		(
			"Total Responses",
			f"{total_responses}",
			"kpi-numeric",
			f"out of {total_responses} respondents",
		),
		(
			"Most Common Daily Social Usage",
			most_common_usage,
			"kpi-text",
			"most selected option",
		),
		(
			"Negatively Impacted (%)",
			f"{negative_pct}%",
			"kpi-numeric",
			"share of respondents reporting negative impact",
		),
		(
			"Distraction Level",
			common_distraction,
			"kpi-text",
			"most selected option",
		),
	]

	for col, (label, value, value_class, subtitle) in zip(cols, cards):
		with col:
			st.markdown(
				f"""
				<div class="kpi-card">
					<div class="kpi-label">{label}</div>
					<div class="kpi-value {value_class}">{value}</div>
					<div class="kpi-sub">{subtitle}</div>
				</div>
				""",
				unsafe_allow_html=True,
			)

