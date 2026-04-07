import pandas as pd
import plotly.express as px
import streamlit as st


STUDY_ORDER = ["Never", "Rarely", "Sometimes", "Often", "Always"]
MULTITASK_ORDER = ["Never", "Rarely", "Sometimes", "Yes frequently"]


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


def _normalize_multitask(value: str) -> str:
	text = str(value).strip().lower()
	if "never" in text:
		return "Never"
	if "rare" in text:
		return "Rarely"
	if "sometimes" in text:
		return "Sometimes"
	if "yes" in text or "often" in text or "frequent" in text:
		return "Yes frequently"
	return "Sometimes"


def render_behaviour(df: pd.DataFrame) -> None:
	st.markdown('<div class="section-header">4. Behaviour While Studying</div>', unsafe_allow_html=True)
	c1, c2 = st.columns(2)

	with c1:
		with st.container():
			st.markdown("<div class='chart-card'>", unsafe_allow_html=True)
			st.markdown("<p class='chart-title'>Use of Social Media While Studying</p>", unsafe_allow_html=True)
			if "use_while_studying" in df.columns and not df.empty:
				use_counts = df["use_while_studying"].value_counts().reindex(STUDY_ORDER, fill_value=0).reset_index()
				use_counts.columns = ["frequency", "count"]
				fig = px.bar(
					use_counts,
					x="frequency",
					y="count",
					color_discrete_sequence=["#7C3AED"],
				)
				fig.update_traces(marker_line_width=0)
				fig.update_xaxes(title=None)
				_style_fig(fig)
				st.plotly_chart(fig, use_container_width=True)
			else:
				st.info("No study usage data available.")
			st.markdown("</div>", unsafe_allow_html=True)

	with c2:
		with st.container():
			st.markdown("<div class='chart-card'>", unsafe_allow_html=True)
			st.markdown("<p class='chart-title'>Multitasking Frequency</p>", unsafe_allow_html=True)
			if "multitask" in df.columns and not df.empty:
				multitask_series = df["multitask"].apply(_normalize_multitask)
				mt_counts = multitask_series.value_counts().reindex(MULTITASK_ORDER, fill_value=0).reset_index()
				mt_counts.columns = ["frequency", "count"]
				fig = px.bar(
					mt_counts,
					x="frequency",
					y="count",
					color_discrete_sequence=["#7C3AED"],
				)
				fig.update_traces(marker_line_width=0)
				fig.update_xaxes(title=None)
				_style_fig(fig)
				st.plotly_chart(fig, use_container_width=True)
			else:
				st.info("No multitasking data available.")
			st.markdown("</div>", unsafe_allow_html=True)


