import time

import streamlit as st


def render_header(total_responses: int, last_updated_epoch: float) -> None:
	seconds_ago = max(0, int(time.time() - last_updated_epoch))
	time_ago = f"{seconds_ago} seconds ago"

	st.markdown(
		f"""
		<div class="header-card">
			<div class="header-left">
				<h1 class="dashboard-title">
					The Influence of Social Media<br>
					<span>on Academic Performance</span>
				</h1>
				<div class="header-meta">
					<span class="response-count">📋 Total Responses: {total_responses}</span>
					<span class="timestamp">Last updated: {time_ago}</span>
				</div>
			</div>
			<div class="header-right">
				<div class="live-badge">
					<div class="live-dot-outer"></div>
					<div class="live-dot-inner"></div>
					<span>LIVE</span>
				</div>
			</div>
		</div>
		""",
		unsafe_allow_html=True,
	)

