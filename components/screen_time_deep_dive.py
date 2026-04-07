import pandas as pd
import plotly.graph_objects as go
import streamlit as st


TIME_ORDER = [
	"Less than 1 hour",
	"1 - 3 hours",
	"3 - 5 hours",
	"5 - 7 hours",
	"More than 7 hours",
]

SCENARIO_COLUMNS = {
	"weekday_screen_time": "Weekdays",
	"weekend_screen_time": "Weekends",
	"academic_use_screen_time": "Academic Use",
	"non_academic_use_screen_time": "Non-Academic Use",
}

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


def render_screen_time_deep_dive(df: pd.DataFrame) -> None:
	st.markdown('<div class="section-header">6. Screen Time Deep Dive</div>', unsafe_allow_html=True)
	with st.container():
		st.markdown("<div class='chart-card'>", unsafe_allow_html=True)
		st.markdown("<p class='chart-title'>Screen Time by Scenario</p>", unsafe_allow_html=True)

		available_cols = [col for col in SCENARIO_COLUMNS if col in df.columns]
		if df.empty or not available_cols:
			st.info("No screen time scenario data available.")
			st.markdown("</div>", unsafe_allow_html=True)
			return

		fig = go.Figure()

		for idx, col in enumerate(available_cols):
			counts = df[col].value_counts().reindex(TIME_ORDER, fill_value=0)
			fig.add_trace(
				go.Bar(
					x=TIME_ORDER,
					y=[int(v) for v in counts.values],
					name=SCENARIO_COLUMNS[col],
					marker_color=MULTI_SERIES_COLORS[idx % len(MULTI_SERIES_COLORS)],
					marker_line_width=0,
				)
			)

		fig.update_layout(
			barmode="group",
			title="Screen Time by Scenario",
			xaxis_title=None,
		)
		_style_fig(fig)
		st.plotly_chart(fig, use_container_width=True)

		st.markdown("</div>", unsafe_allow_html=True)

