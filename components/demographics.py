import pandas as pd
import plotly.express as px
import streamlit as st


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


def render_demographics(df: pd.DataFrame) -> None:
	st.markdown('<div class="section-header">2. Demographics</div>', unsafe_allow_html=True)
	c1, c2 = st.columns(2)

	with c1:
		with st.container():
			st.markdown("<div class='chart-card'>", unsafe_allow_html=True)
			st.markdown("<p class='chart-title'>Gender Distribution</p>", unsafe_allow_html=True)
			if "gender" in df.columns and not df.empty:
				gender_counts = df["gender"].value_counts().reset_index()
				gender_counts.columns = ["gender", "count"]
				fig = px.pie(
					gender_counts,
					names="gender",
					values="count",
					hole=0.6,
					color_discrete_sequence=PIE_COLORS,
				)
				fig.update_traces(marker_line_width=0)
				fig.add_annotation(
					text=f"{int(gender_counts['count'].sum())}",
					x=0.5,
					y=0.5,
					showarrow=False,
					font=dict(size=20, color="#E2E8F0"),
				)
				_style_fig(fig)
				st.plotly_chart(fig, use_container_width=True)
			else:
				st.info("No gender data available.")
			st.markdown("</div>", unsafe_allow_html=True)

	with c2:
		with st.container():
			st.markdown("<div class='chart-card'>", unsafe_allow_html=True)
			st.markdown("<p class='chart-title'>Respondents by Year/Level</p>", unsafe_allow_html=True)
			if "year_level" in df.columns and not df.empty:
				year_order = [
					"Certificate Level",
					"Advance Diploma Level ( 1st Year )",
					"Higher National Diploma Level ( 2nd Year )",
					"Degree ( 3rd Year )",
				]
				year_counts = df["year_level"].value_counts().reindex(year_order, fill_value=0).reset_index()
				year_counts.columns = ["year_level", "count"]
				fig = px.bar(
					year_counts,
					x="year_level",
					y="count",
					color_discrete_sequence=["#7C3AED"],
				)
				fig.update_traces(marker_line_width=0)
				fig.update_xaxes(title=None)
				_style_fig(fig)
				st.plotly_chart(fig, use_container_width=True)
			else:
				st.info("No year/level data available.")
			st.markdown("</div>", unsafe_allow_html=True)

