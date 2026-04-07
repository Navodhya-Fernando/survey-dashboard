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

MULTI_SERIES_COLORS = ["#7C3AED", "#06B6D4", "#A78BFA", "#0EA5E9"]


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


def _impact_bucket(value: str) -> str:
	text = str(value).lower()
	if "negative" in text or "negatively" in text or "worse" in text:
		return "Negatively"
	if "positive" in text or "improved" in text or "better" in text:
		return "Positively"
	return "No impact"


def render_academic_impact(df: pd.DataFrame) -> None:
	st.markdown('<div class="section-header">5. Academic Impact</div>', unsafe_allow_html=True)

	with st.container():
		st.markdown("<div class='chart-card'>", unsafe_allow_html=True)
		st.markdown("<p class='chart-title'>Daily Social Media Time vs Academic Satisfaction</p>", unsafe_allow_html=True)
		if {"social_media_time_daily", "academic_satisfaction"}.issubset(df.columns) and not df.empty:
			corr_df = (
				df.groupby(["social_media_time_daily", "academic_satisfaction"]).size().reset_index(name="count")
			)
			fig = px.bar(
				corr_df,
				x="social_media_time_daily",
				y="count",
				color="academic_satisfaction",
				barmode="group",
				category_orders={"social_media_time_daily": TIME_ORDER},
				color_discrete_sequence=MULTI_SERIES_COLORS,
			)
			fig.update_traces(marker_line_width=0)
			fig.update_xaxes(title=None)
			_style_fig(fig)
			st.plotly_chart(fig, use_container_width=True)
		else:
			st.info("Not enough data for social media time vs satisfaction.")
		st.markdown("</div>", unsafe_allow_html=True)

	with st.container():
		st.markdown("<div class='chart-card'>", unsafe_allow_html=True)
		st.markdown("<p class='chart-title'>Perceived Impact by Degree Program</p>", unsafe_allow_html=True)
		if {"perceived_impact", "degree_program"}.issubset(df.columns) and not df.empty:
			impact_df = df.copy()
			impact_df["impact_group"] = impact_df["perceived_impact"].apply(_impact_bucket)
			grouped = impact_df.groupby(["degree_program", "impact_group"]).size().reset_index(name="count")
			fig = px.bar(
				grouped,
				x="degree_program",
				y="count",
				color="impact_group",
				barmode="group",
				color_discrete_sequence=MULTI_SERIES_COLORS,
			)
			fig.update_traces(marker_line_width=0)
			fig.update_xaxes(title=None)
			_style_fig(fig)
			st.plotly_chart(fig, use_container_width=True)
		else:
			st.info("Not enough data for impact by degree program.")
		st.markdown("</div>", unsafe_allow_html=True)

	with st.container():
		st.markdown("<div class='chart-card'>", unsafe_allow_html=True)
		st.markdown("<p class='chart-title'>Ways Social Media Influenced Academic Performance</p>", unsafe_allow_html=True)
		if "influence_ways" in df.columns and not df.empty:
			exploded = df["influence_ways"].fillna("").astype(str).str.split(",").explode().str.strip()
			exploded = exploded[exploded != ""]
			influence_counts = exploded.value_counts().sort_values().reset_index()
			influence_counts.columns = ["influence", "count"]
			fig = px.bar(
				influence_counts,
				x="count",
				y="influence",
				orientation="h",
				color_discrete_sequence=["#7C3AED"],
			)
			fig.update_traces(marker_line_width=0)
			_style_fig(fig)
			st.plotly_chart(fig, use_container_width=True)
		else:
			st.info("No influence data available.")
		st.markdown("</div>", unsafe_allow_html=True)


