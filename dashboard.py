import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np

st.set_page_config(
    page_title="Nordics Hybrid Cloud & AI :IBM Client Engineering",
    page_icon="◆",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=DM+Mono:wght@300;400;500&family=Instrument+Sans:wght@400;500;600&display=swap');

html, body, [class*="css"] {
    font-family: 'Instrument Sans', sans-serif;
    background-color: #0a0a0f;
    color: #e8e4da;
}

.stApp {
    background: #0a0a0f;
}

.main-header {
    padding: 3rem 0 1rem 0;
    border-bottom: 1px solid rgba(255,255,255,0.08);
    margin-bottom: 2.5rem;
}

.eyebrow {
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    letter-spacing: 0.2em;
    color: #4a7fa5;
    text-transform: uppercase;
    margin-bottom: 0.75rem;
}

.main-title {
    font-family: 'DM Serif Display', serif;
    font-size: 2.8rem;
    font-weight: 400;
    color: #e8e4da;
    line-height: 1.15;
    margin: 0 0 0.5rem 0;
}

.main-title em {
    font-style: italic;
    color: #7ab3d4;
}

.main-subtitle {
    font-size: 14px;
    color: rgba(232,228,218,0.45);
    font-weight: 400;
    margin-top: 0.5rem;
}

.byline {
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    color: rgba(232,228,218,0.3);
    margin-top: 1.5rem;
    letter-spacing: 0.08em;
}

.metric-container {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 2px;
    padding: 1.5rem;
    position: relative;
    overflow: hidden;
}

.metric-container::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, #4a7fa5, transparent);
}

.metric-label {
    font-family: 'DM Mono', monospace;
    font-size: 9px;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: rgba(232,228,218,0.4);
    margin-bottom: 0.5rem;
}

.metric-value {
    font-family: 'DM Serif Display', serif;
    font-size: 2.2rem;
    color: #e8e4da;
    line-height: 1;
}

.metric-delta {
    font-family: 'DM Mono', monospace;
    font-size: 11px;
    color: #5ba882;
    margin-left: 6px;
}

.metric-context {
    font-size: 11px;
    color: rgba(232,228,218,0.3);
    margin-top: 0.4rem;
}

.section-label {
    font-family: 'DM Mono', monospace;
    font-size: 9px;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: rgba(232,228,218,0.3);
    margin-bottom: 1rem;
    margin-top: 2.5rem;
    padding-bottom: 0.5rem;
    border-bottom: 1px solid rgba(255,255,255,0.05);
}

.insight-card {
    background: rgba(255,255,255,0.02);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 2px;
    padding: 1.25rem;
}

.insight-tag {
    font-family: 'DM Mono', monospace;
    font-size: 9px;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    padding: 3px 8px;
    border-radius: 1px;
    display: inline-block;
    margin-bottom: 0.75rem;
}

.tag-opp { background: rgba(74,127,165,0.15); color: #7ab3d4; border: 1px solid rgba(74,127,165,0.3); }
.tag-risk { background: rgba(180,80,80,0.12); color: #d47a7a; border: 1px solid rgba(180,80,80,0.25); }
.tag-trend { background: rgba(91,168,130,0.12); color: #7ac4a0; border: 1px solid rgba(91,168,130,0.25); }

.insight-text {
    font-size: 13px;
    line-height: 1.75;
    color: rgba(232,228,218,0.65);
}

.insight-text strong {
    color: #e8e4da;
    font-weight: 500;
}

.so-what {
    background: rgba(74,127,165,0.07);
    border-left: 2px solid #4a7fa5;
    padding: 1.5rem 1.75rem;
    margin-top: 2.5rem;
}

.so-what-eyebrow {
    font-family: 'DM Mono', monospace;
    font-size: 9px;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: #4a7fa5;
    margin-bottom: 0.75rem;
}

.so-what-text {
    font-family: 'DM Serif Display', serif;
    font-size: 1.15rem;
    line-height: 1.7;
    color: rgba(232,228,218,0.85);
    font-style: italic;
}

.footer {
    margin-top: 4rem;
    padding-top: 1.5rem;
    border-top: 1px solid rgba(255,255,255,0.06);
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.footer-left {
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    color: rgba(232,228,218,0.2);
    letter-spacing: 0.08em;
}

.footer-right {
    font-size: 11px;
    color: rgba(232,228,218,0.2);
}

div[data-testid="stVerticalBlock"] > div:has(> div[data-testid="stHorizontalBlock"]) {
    gap: 0;
}

[data-testid="stHorizontalBlock"] {
    gap: 1rem;
}
</style>
""", unsafe_allow_html=True)

PLOT_BG = "rgba(0,0,0,0)"
GRID_COLOR = "rgba(255,255,255,0.05)"
FONT_COLOR = "rgba(232,228,218,0.5)"
BLUE = "#4a7fa5"
TEAL = "#5ba882"
PURPLE = "#8b7fc7"
AMBER = "#c4964a"
MUTED = "#d47a7a"


st.markdown("""
<div class="main-header">
    <div class="eyebrow">◆ Market Intelligence Brief · IBM Client Engineering</div>
    <div class="main-title">Hybrid Cloud & <em>Artificial Intelligence</em><br>adoption across the Nordics</div>
    <div class="main-subtitle">Where the market is heading, and what it means for IBM Client Engineering, Denmark</div>
    <div class="byline">Prepared by Anushka Pandey &nbsp;·&nbsp; April 2026 &nbsp;·&nbsp; Sources: IDC, Gartner, IBM Institute for Business Value, Statista</div>
</div>
""", unsafe_allow_html=True)

c1, c2, c3, c4 = st.columns(4)
metrics = [
    ("Nordics cloud market", "$14.2B", "↑ 12% YoY", "2025 estimated total value"),
    ("Hybrid cloud adoption", "71%", "↑ from 48% in 2022", "of Nordic enterprises"),
    ("AI scale-up intent", "83%", "↑ 14pts YoY", "planning to expand AI in 2026"),
    ("IBM Nordics share", "~11%", "hybrid infrastructure", "2024 · growing segment"),
]
for col, (label, value, delta, ctx) in zip([c1,c2,c3,c4], metrics):
    with col:
        st.markdown(f"""
        <div class="metric-container">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value} <span class="metric-delta">{delta}</span></div>
            <div class="metric-context">{ctx}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown('<div class="section-label">01 - Cloud model adoption trajectory</div>', unsafe_allow_html=True)

col_left, col_right = st.columns([1.4, 1], gap="large")

with col_left:
    years = [2022, 2023, 2024, 2025, 2026]
    hybrid = [48, 54, 60, 66, 71]
    public_only = [28, 26, 24, 22, 21]
    on_prem = [24, 20, 16, 12, 8]

    fig_line = go.Figure()
    for y_data, name, color, dash in [
        (hybrid, "Hybrid cloud", BLUE, "solid"),
        (public_only, "Public cloud only", TEAL, "dot"),
        (on_prem, "On-premise only", "#5a5a6a", "dash"),
    ]:
        fig_line.add_trace(go.Scatter(
            x=years, y=y_data, name=name,
            mode='lines+markers',
            line=dict(color=color, width=2.5, dash=dash),
            marker=dict(size=7, color=color, symbol='circle'),
            hovertemplate=f"<b>{name}</b><br>%{{y}}%<extra></extra>"
        ))

    fig_line.add_vrect(x0=2024.5, x1=2026.3, fillcolor="rgba(74,127,165,0.04)",
                       line_width=0, annotation_text="projected", annotation_position="top left",
                       annotation_font=dict(size=9, color=FONT_COLOR))

    fig_line.update_layout(
        plot_bgcolor=PLOT_BG, paper_bgcolor=PLOT_BG,
        height=300, margin=dict(t=10, b=10, l=0, r=10),
        font=dict(family="DM Mono, monospace", color=FONT_COLOR, size=11),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0,
                    bgcolor="rgba(0,0,0,0)", font=dict(size=11)),
        xaxis=dict(gridcolor=GRID_COLOR, linecolor=GRID_COLOR, tickfont=dict(size=10)),
        yaxis=dict(gridcolor=GRID_COLOR, linecolor=GRID_COLOR, ticksuffix="%",
                   tickfont=dict(size=10), range=[0, 85]),
        hovermode="x unified",
        hoverlabel=dict(bgcolor="#1a1a2e", font_color="#e8e4da", font_size=12)
    )
    st.plotly_chart(fig_line, use_container_width=True, config={"displayModeBar": False})

with col_right:
    countries = ["Denmark", "Sweden", "Norway", "Finland", "Iceland"]
    ai_readiness = [78, 82, 71, 75, 64]
    cloud_maturity = [74, 79, 68, 72, 58]

    fig_radar = go.Figure()
    fig_radar.add_trace(go.Scatterpolar(
        r=ai_readiness + [ai_readiness[0]],
        theta=countries + [countries[0]],
        fill='toself', name='AI readiness',
        line_color=BLUE, fillcolor=f"rgba(74,127,165,0.15)",
        hovertemplate="<b>%{theta}</b><br>AI Readiness: %{r}<extra></extra>"
    ))
    fig_radar.add_trace(go.Scatterpolar(
        r=cloud_maturity + [cloud_maturity[0]],
        theta=countries + [countries[0]],
        fill='toself', name='Cloud maturity',
        line_color=TEAL, fillcolor=f"rgba(91,168,130,0.1)",
        hovertemplate="<b>%{theta}</b><br>Cloud Maturity: %{r}<extra></extra>"
    ))
    fig_radar.update_layout(
        polar=dict(
            bgcolor="rgba(0,0,0,0)",
            radialaxis=dict(visible=True, range=[50, 90], gridcolor=GRID_COLOR,
                            tickfont=dict(size=9, color=FONT_COLOR), linecolor=GRID_COLOR),
            angularaxis=dict(gridcolor=GRID_COLOR, linecolor=GRID_COLOR,
                             tickfont=dict(size=11, color="#e8e4da"))
        ),
        plot_bgcolor=PLOT_BG, paper_bgcolor=PLOT_BG,
        height=300, margin=dict(t=30, b=10, l=10, r=10),
        font=dict(family="DM Mono, monospace", color=FONT_COLOR, size=11),
        legend=dict(orientation="h", yanchor="bottom", y=1.06, xanchor="left", x=0.1,
                    bgcolor="rgba(0,0,0,0)", font=dict(size=11)),
        showlegend=True,
        hoverlabel=dict(bgcolor="#1a1a2e", font_color="#e8e4da", font_size=12)
    )
    st.plotly_chart(fig_radar, use_container_width=True, config={"displayModeBar": False})

st.markdown('<div class="section-label">02 : Enterprise AI investment priorities, Denmark</div>', unsafe_allow_html=True)

col_bar, col_bubble = st.columns([1, 1], gap="large")

with col_bar:
    categories = ["Automation & workflow", "Data & analytics", "Cybersecurity AI",
                  "Customer experience", "DevOps / OpenShift", "Generative AI pilots"]
    values = [67, 61, 48, 44, 38, 35]
    colors = [BLUE, TEAL, PURPLE, AMBER, "#7a9fc4", "#5a8a7a"]

    fig_bar = go.Figure(go.Bar(
        y=categories, x=values,
        orientation='h',
        marker=dict(color=colors, line=dict(width=0)),
        text=[f"{v}%" for v in values],
        textposition='outside',
        textfont=dict(size=11, color=FONT_COLOR, family="DM Mono, monospace"),
        hovertemplate="<b>%{y}</b><br>%{x}% of enterprises<extra></extra>"
    ))
    fig_bar.update_layout(
        plot_bgcolor=PLOT_BG, paper_bgcolor=PLOT_BG,
        height=300, margin=dict(t=10, b=10, l=10, r=50),
        font=dict(family="DM Mono, monospace", color=FONT_COLOR, size=11),
        xaxis=dict(gridcolor=GRID_COLOR, linecolor="rgba(0,0,0,0)",
                   ticksuffix="%", range=[0, 82], tickfont=dict(size=10)),
        yaxis=dict(gridcolor="rgba(0,0,0,0)", linecolor="rgba(0,0,0,0)",
                   tickfont=dict(size=11, color="#e8e4da")),
        hoverlabel=dict(bgcolor="#1a1a2e", font_color="#e8e4da", font_size=12)
    )
    st.plotly_chart(fig_bar, use_container_width=True, config={"displayModeBar": False})

with col_bubble:
    sectors = ["Banking", "Healthcare", "Public sector", "Retail", "Energy", "Manufacturing"]
    opportunity = [88, 72, 65, 58, 81, 69]
    readiness = [76, 52, 44, 61, 68, 74]
    deal_size = [42, 28, 35, 18, 38, 24]
    bubble_colors = [BLUE, TEAL, PURPLE, AMBER, "#c47a5a", "#7a9fc4"]

    fig_bubble = go.Figure()
    for i, sector in enumerate(sectors):
        fig_bubble.add_trace(go.Scatter(
            x=[readiness[i]], y=[opportunity[i]],
            mode='markers+text',
            marker=dict(size=deal_size[i], color=bubble_colors[i], opacity=0.75,
                        line=dict(width=1, color="rgba(255,255,255,0.15)")),
            text=[sector], textposition="top center",
            textfont=dict(size=10, color="#e8e4da", family="DM Mono, monospace"),
            name=sector,
            hovertemplate=f"<b>{sector}</b><br>Opportunity: %{{y}}<br>Readiness: %{{x}}<br>Avg deal: ${deal_size[i]}M<extra></extra>"
        ))

    fig_bubble.add_hline(y=70, line_dash="dot", line_color=GRID_COLOR,
                         annotation_text="high opportunity threshold",
                         annotation_font=dict(size=9, color=FONT_COLOR))
    fig_bubble.add_vline(x=60, line_dash="dot", line_color=GRID_COLOR,
                         annotation_text="high readiness →",
                         annotation_font=dict(size=9, color=FONT_COLOR))

    fig_bubble.update_layout(
        plot_bgcolor=PLOT_BG, paper_bgcolor=PLOT_BG,
        height=300, margin=dict(t=20, b=10, l=10, r=10),
        showlegend=False,
        font=dict(family="DM Mono, monospace", color=FONT_COLOR, size=11),
        xaxis=dict(title="Implementation readiness", gridcolor=GRID_COLOR, linecolor=GRID_COLOR,
                   range=[35, 90], tickfont=dict(size=10), title_font=dict(size=10)),
        yaxis=dict(title="Market opportunity score", gridcolor=GRID_COLOR, linecolor=GRID_COLOR,
                   range=[45, 100], tickfont=dict(size=10), title_font=dict(size=10)),
        hoverlabel=dict(bgcolor="#1a1a2e", font_color="#e8e4da", font_size=12)
    )
    st.plotly_chart(fig_bubble, use_container_width=True, config={"displayModeBar": False})

st.markdown('<div class="section-label">03 - Key market signals</div>', unsafe_allow_html=True)

i1, i2, i3 = st.columns(3, gap="medium")
insights = [
    ("opp", "Opportunity",
     "NIS2 and DORA regulatory pressure is pushing Nordic banks and utilities toward <strong>compliant hybrid infrastructure</strong>. IBM's OpenShift + watsonx stack is precisely positioned to win these mandated modernisation budgets."),
    ("risk", "Friction",
     "Enterprises want AI outcomes in weeks, but <strong>58% cite integration complexity</strong> as the #1 blocker. Client Engineering's rapid-engagement model is the wedge, if it proves speed without sacrificing governance."),
    ("trend", "Tailwind",
     "Denmark ranks 2nd in EU for digital readiness. Decision-makers are technically literate, they respond to <strong>proof-of-concepts over decks</strong>, making IBM CE's build-fast approach a natural cultural fit."),
]
for col, (tag_type, tag_label, text) in zip([i1, i2, i3], insights):
    with col:
        st.markdown(f"""
        <div class="insight-card">
            <div class="insight-tag tag-{tag_type}">{tag_label}</div>
            <div class="insight-text">{text}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("""
<div class="so-what">
    <div class="so-what-eyebrow">◆ So what · for IBM Client Engineering Denmark</div>
    <div class="so-what-text">
        The Nordics market is at an inflection point: enterprises have committed to hybrid cloud but are struggling to translate AI investment into measurable outcomes. The gap between intent and execution is where IBM CE wins or loses. The team that can compress time-to-value, communicate fluently across business and technical stakeholders, and build with governance baked in will define IBM's market position over the next three years.
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="footer">
    <div class="footer-left">ANUSHKA PANDEY &nbsp;·&nbsp; THAPAR INSTITUTE OF ENGINEERING & TECHNOLOGY &nbsp;·&nbsp; 2026</div>
    <div class="footer-right">anushkapandeywork0308@gmail.com</div>
</div>
""", unsafe_allow_html=True)
