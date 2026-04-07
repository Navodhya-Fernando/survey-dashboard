import pandas as pd
import plotly.express as px
import streamlit as st


TIME_ORDER = [
	"Less than 1 hour",
	"1 - 3 hours",
	"3 - 5 hours",
	"5 - 7 hours",
	"More than 7 hours",
]

PIE_COLORS = ["#7C3AED", "#06B6D4", "#A78BFA", "#0EA5E9", "#8B5CF6", "#22D3EE"]


def _style_fig(fig):
	fig.update_layout(
		paper_bgcolor="rgba(0,0,0,0)",
		plot_bgcolor="rgba(0,0,0,0)",
		font=dict(family="Inter", color="#94A3B8"),
		margin=dict(l=0, r=0, t=10, b=0),
		legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#94A3B8")),
		xaxis=dict(
			gridcolor="rgba(255,255,255,0.05)",
			linecolor="rgba(255,255,255,0.1)",
			tickfont=dict(color="#64748B"),
		),
		yaxis=dict(
			gridcolor="rgba(255,255,255,0.05)",
			linecolor="rgba(255,255,255,0.1)",
			tickfont=dict(color="#64748B"),
		),
		hoverlabel=dict(
			bgcolor="#1E1B4B",
			bordercolor="#7C3AED",
			font=dict(color="white"),
		),
	)
	return fig


def _normalize_purpose(value: str) -> str:
	text = str(value).lower()
	if "both" in text:
		return "Both"
	if "academic" in text and "non" in text:
		return "Both"
	if "academic" in text:
		return "Academic"
	if "non" in text:
		return "Non-academic"
	return "Other"


def render_usage(df: pd.DataFrame) -> None:
	st.markdown('<div class="section-header">3. Social Media Usage</div>', unsafe_allow_html=True)

	top_left, top_right = st.columns(2)

	with top_left:
		with st.container():
			st.markdown("<div class='chart-card'>", unsafe_allow_html=True)
			st.markdown("<p class='chart-title'>Platforms Used for Academic Purposes</p>", unsafe_allow_html=True)
			if "academic_platforms" in df.columns and not df.empty:
				exploded = (
					df["academic_platforms"]
					.fillna("")
					.astype(str)
					.str.split(",")
					.explode()
					.str.strip()
				)
				exploded = exploded[exploded != ""]
				platform_counts = exploded.value_counts().sort_values().reset_index()
				platform_counts.columns = ["platform", "count"]
				fig = px.bar(
					platform_counts,
					x="count",
					y="platform",
					orientation="h",
					color_discrete_sequence=["#7C3AED"],
				)
				fig.update_traces(marker_line_width=0)
				_style_fig(fig)
				st.plotly_chart(fig, use_container_width=True)
			else:
				st.info("No platform data available.")
			st.markdown("</div>", unsafe_allow_html=True)

	with top_right:
		with st.container():
			st.markdown("<div class='chart-card'>", unsafe_allow_html=True)
			st.markdown("<p class='chart-title'>Daily Social Media Time Distribution</p>", unsafe_allow_html=True)
			if "social_media_time_daily" in df.columns and not df.empty:
				time_counts = df["social_media_time_daily"].value_counts().reindex(TIME_ORDER, fill_value=0).reset_index()
				time_counts.columns = ["time_bracket", "count"]
				fig = px.bar(
					time_counts,
					x="time_bracket",
					y="count",
					color_discrete_sequence=["#7C3AED"],
				)
				fig.update_traces(marker_line_width=0)
				fig.update_xaxes(title=None)
				_style_fig(fig)
				st.plotly_chart(fig, use_container_width=True)
			else:
				st.info("No daily social media time data available.")
			st.markdown("</div>", unsafe_allow_html=True)

	with st.container():
		st.markdown("<div class='chart-card'>", unsafe_allow_html=True)
		st.markdown("<p class='chart-title'>Primary Purpose of Social Media Usage</p>", unsafe_allow_html=True)
		if "primary_purpose" in df.columns and not df.empty:
			purpose_series = df["primary_purpose"].apply(_normalize_purpose)
			purpose_counts = purpose_series.value_counts().reset_index()
			purpose_counts.columns = ["purpose", "count"]
			fig = px.pie(
				purpose_counts,
				names="purpose",
				values="count",
				color_discrete_sequence=PIE_COLORS,
			)
			fig.update_traces(marker_line_width=0)
			_style_fig(fig)
			st.plotly_chart(fig, use_container_width=True)
		else:
			st.info("No primary purpose data available.")
		st.markdown("</div>", unsafe_allow_html=True)


