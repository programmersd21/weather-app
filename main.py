from datetime import datetime, timedelta

import pandas as pd
import plotly.graph_objects as go
import requests
import streamlit as st

st.set_page_config(
    page_title="Atmos — Weather Intelligence",
    page_icon="🌤",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,300;0,9..40,400;0,9..40,500;0,9..40,600;1,9..40,300&family=Syne:wght@700;800&display=swap');

*, html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    box-sizing: border-box;
}

.stApp {
    background: #080d18;
    background-image:
        radial-gradient(ellipse 80% 50% at 20% 0%, rgba(30,80,160,0.18) 0%, transparent 60%),
        radial-gradient(ellipse 60% 40% at 80% 100%, rgba(10,50,120,0.12) 0%, transparent 60%);
    color: #dde6f0;
    min-height: 100vh;
}

.block-container {
    padding: 2.5rem 3.5rem 5rem 3.5rem !important;
    max-width: 1320px !important;
}

/* ─── TYPOGRAPHY ─────────────────────────────────────────── */
h1, h2, h3 { font-family: 'Syne', sans-serif; }

.hero-eyebrow {
    font-size: 0.68rem;
    font-weight: 600;
    letter-spacing: 0.22em;
    color: #3a6ea8;
    text-transform: uppercase;
    margin-bottom: 0.5rem;
}

.hero-title {
    font-family: 'Syne', sans-serif;
    font-size: 3.6rem;
    font-weight: 800;
    background: linear-gradient(125deg, #f0f4ff 0%, #8ec5ff 55%, #4a9eff 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    line-height: 1.05;
    margin: 0;
    letter-spacing: -0.02em;
}

.hero-sub {
    font-size: 0.95rem;
    color: #4a6e90;
    font-weight: 300;
    margin-top: 0.5rem;
    letter-spacing: 0.03em;
    font-style: italic;
}

/* ─── SEARCH ──────────────────────────────────────────────── */
.search-shell {
    position: relative;
    margin-bottom: 0.4rem;
}

div[data-testid="stTextInput"] > div {
    position: relative;
}

div[data-testid="stTextInput"] input {
    background: #e8eef8 !important;
    border: 1.5px solid rgba(74,158,255,0.25) !important;
    border-radius: 14px !important;
    color: #0e1826 !important;
    caret-color: #1a6bd4 !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 1rem !important;
    font-weight: 500 !important;
    padding: 0.78rem 1.1rem !important;
    transition: all 0.22s ease !important;
    box-shadow: 0 2px 12px rgba(0,0,0,0.18), inset 0 1px 2px rgba(255,255,255,0.6) !important;
}

div[data-testid="stTextInput"] input:focus {
    background: #f2f6ff !important;
    border-color: rgba(74,158,255,0.65) !important;
    box-shadow: 0 0 0 4px rgba(74,158,255,0.1), 0 2px 16px rgba(0,0,0,0.2) !important;
}

div[data-testid="stTextInput"] input::placeholder {
    color: #7a9abb !important;
    font-weight: 400 !important;
    font-style: italic !important;
}

div[data-testid="stTextInput"] label { display: none !important; }

/* ─── SUGGESTION DROPDOWN ─────────────────────────────────── */
.suggestions-box {
    background: #0e1826;
    border: 1px solid rgba(74,158,255,0.2);
    border-radius: 14px;
    overflow: hidden;
    box-shadow: 0 16px 48px rgba(0,0,0,0.5), 0 4px 16px rgba(0,0,0,0.3);
    margin-top: 0.3rem;
    animation: suggFade 0.15s ease;
}

@keyframes suggFade {
    from { opacity: 0; transform: translateY(-6px); }
    to   { opacity: 1; transform: translateY(0); }
}

.sugg-header {
    font-size: 0.62rem;
    font-weight: 600;
    letter-spacing: 0.18em;
    color: #2e5070;
    text-transform: uppercase;
    padding: 0.7rem 1.1rem 0.4rem;
    border-bottom: 1px solid rgba(74,158,255,0.07);
}

div[data-suggestion-item] button,
.stButton[data-suggestion] button {
    all: unset;
}

/* ─── SUGGESTION BUTTONS ──────────────────────────────────── */
.suggestion-btn > div > button,
div[data-testid="stButton"].suggestion-btn button {
    background: transparent !important;
    border: none !important;
    border-radius: 0 !important;
    border-bottom: 1px solid rgba(74,158,255,0.06) !important;
    color: #c8d8eb !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.9rem !important;
    font-weight: 400 !important;
    padding: 0.7rem 1.1rem !important;
    text-align: left !important;
    width: 100% !important;
    display: block !important;
    transition: background 0.12s ease, color 0.12s ease !important;
    box-shadow: none !important;
}

div[data-testid="stButton"].suggestion-btn button:hover {
    background: rgba(74,158,255,0.1) !important;
    color: #7eb8f7 !important;
    border-color: transparent !important;
}

/* ─── SEARCH BUTTON ───────────────────────────────────────── */
.stButton:not(.suggestion-btn) button {
    background: linear-gradient(135deg, #1a4d8c 0%, #0f3265 100%) !important;
    border: 1.5px solid rgba(74,158,255,0.35) !important;
    border-radius: 12px !important;
    color: #7eb8f7 !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.9rem !important;
    letter-spacing: 0.04em !important;
    padding: 0.78rem 1.5rem !important;
    transition: all 0.2s ease !important;
    box-shadow: 0 2px 12px rgba(0,0,0,0.3) !important;
    height: 100% !important;
}

.stButton:not(.suggestion-btn) button:hover {
    background: linear-gradient(135deg, #1e5ea8 0%, #133878 100%) !important;
    border-color: rgba(74,158,255,0.6) !important;
    color: #a8d4ff !important;
    box-shadow: 0 4px 20px rgba(74,158,255,0.15) !important;
}

/* ─── WEATHER HERO ────────────────────────────────────────── */
.weather-hero {
    background: linear-gradient(145deg, rgba(74,158,255,0.1) 0%, rgba(20,60,120,0.07) 100%);
    border: 1px solid rgba(74,158,255,0.18);
    border-radius: 24px;
    padding: 2.4rem 2.8rem;
    margin: 1.8rem 0;
    position: relative;
    overflow: hidden;
}

.weather-hero::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(74,158,255,0.4), rgba(126,184,247,0.2), transparent);
}

.weather-hero::after {
    content: '';
    position: absolute;
    top: -80px; right: -80px;
    width: 280px; height: 280px;
    background: radial-gradient(circle, rgba(74,158,255,0.07) 0%, transparent 70%);
    border-radius: 50%;
    pointer-events: none;
}

.temp-display {
    font-family: 'Syne', sans-serif;
    font-size: 6rem;
    font-weight: 800;
    color: #edf2fb;
    line-height: 1;
    letter-spacing: -0.03em;
}

.location-name {
    font-family: 'Syne', sans-serif;
    font-size: 1.55rem;
    font-weight: 700;
    color: #c4d6ec;
    letter-spacing: -0.01em;
}

.weather-desc { font-size: 0.95rem; color: #4a6e90; margin-top: 0.25rem; }

/* ─── METRIC CARDS ────────────────────────────────────────── */
.metric-card {
    background: linear-gradient(150deg, rgba(255,255,255,0.055) 0%, rgba(255,255,255,0.018) 100%);
    border: 1px solid rgba(126,184,247,0.11);
    border-radius: 18px;
    padding: 1.5rem 1.7rem;
    position: relative;
    overflow: hidden;
    height: 100%;
    transition: border-color 0.25s ease, box-shadow 0.25s ease;
}

.metric-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 1.5px;
    background: linear-gradient(90deg, transparent, rgba(74,158,255,0.45), transparent);
}

.metric-card:hover {
    border-color: rgba(74,158,255,0.22);
    box-shadow: 0 8px 32px rgba(74,158,255,0.06);
}

.metric-label {
    font-size: 0.68rem;
    font-weight: 600;
    color: #385e7a;
    text-transform: uppercase;
    letter-spacing: 0.15em;
    margin-bottom: 0.7rem;
}

.metric-value {
    font-family: 'Syne', sans-serif;
    font-size: 2.3rem;
    font-weight: 700;
    color: #edf2fb;
    line-height: 1;
}

.metric-unit { font-size: 0.85rem; color: #4a9eff; margin-left: 3px; font-family: 'DM Sans', sans-serif; font-weight: 400; }
.metric-sub  { font-size: 0.75rem; color: #385e7a; margin-top: 0.35rem; }

/* ─── SECTION LABEL ───────────────────────────────────────── */
.section-label {
    font-size: 0.68rem;
    font-weight: 600;
    color: #2e5070;
    text-transform: uppercase;
    letter-spacing: 0.2em;
    margin: 0 0 1rem 0;
    display: flex;
    align-items: center;
    gap: 0.6rem;
}

.section-label::after {
    content: '';
    flex: 1;
    height: 1px;
    background: linear-gradient(90deg, rgba(74,158,255,0.14), transparent);
}

/* ─── FORECAST CARDS ──────────────────────────────────────── */
.forecast-card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(126,184,247,0.09);
    border-radius: 16px;
    padding: 1.1rem 0.6rem;
    text-align: center;
    transition: all 0.2s ease;
    cursor: default;
}

.forecast-card:hover {
    background: rgba(74,158,255,0.07);
    border-color: rgba(74,158,255,0.22);
    transform: translateY(-2px);
    box-shadow: 0 8px 24px rgba(0,0,0,0.2);
}

.forecast-day   { font-size: 0.68rem; font-weight: 600; color: #2e5070; text-transform: uppercase; letter-spacing: 0.12em; }
.forecast-emoji { font-size: 1.7rem; margin: 0.5rem 0 0.3rem; display: block; }

.forecast-high {
    font-family: 'Syne', sans-serif;
    font-size: 1.25rem;
    font-weight: 700;
    color: #edf2fb;
}

.forecast-low  { font-size: 0.82rem; color: #2e5070; margin-top: 0.1rem; }

/* ─── ERROR ───────────────────────────────────────────────── */
.error-box {
    background: rgba(255,60,60,0.07);
    border: 1px solid rgba(255,80,80,0.18);
    border-radius: 14px;
    padding: 1.1rem 1.4rem;
    color: #e08080;
    font-size: 0.88rem;
}

/* ─── TABS ────────────────────────────────────────────────── */
div[data-testid="stTabs"] [data-baseweb="tab-list"] {
    background: rgba(255,255,255,0.025) !important;
    border-radius: 12px !important;
    padding: 5px !important;
    gap: 0 !important;
    border: 1px solid rgba(126,184,247,0.07) !important;
}

div[data-testid="stTabs"] [data-baseweb="tab"] {
    border-radius: 9px !important;
    color: #2e5070 !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.83rem !important;
    font-weight: 500 !important;
    padding: 0.48rem 1.3rem !important;
    transition: all 0.18s !important;
    letter-spacing: 0.02em !important;
}

div[data-testid="stTabs"] [aria-selected="true"] {
    background: rgba(74,158,255,0.13) !important;
    color: #7eb8f7 !important;
}

div[data-testid="stTabs"] [data-baseweb="tab-highlight"] { display: none !important; }

/* ─── SPINNER ─────────────────────────────────────────────── */
.stSpinner > div { border-top-color: #4a9eff !important; }

/* ─── HIDE CHROME ─────────────────────────────────────────── */
footer, #MainMenu, header { display: none !important; }
</style>
""",
    unsafe_allow_html=True,
)

WMO_CODES = {
    0: ("Clear Sky", "☀️"),
    1: ("Mainly Clear", "🌤️"),
    2: ("Partly Cloudy", "⛅"),
    3: ("Overcast", "☁️"),
    45: ("Foggy", "🌫️"),
    48: ("Icy Fog", "🌫️"),
    51: ("Light Drizzle", "🌦️"),
    53: ("Drizzle", "🌦️"),
    55: ("Heavy Drizzle", "🌧️"),
    61: ("Light Rain", "🌧️"),
    63: ("Rain", "🌧️"),
    65: ("Heavy Rain", "🌧️"),
    71: ("Light Snow", "🌨️"),
    73: ("Snow", "❄️"),
    75: ("Heavy Snow", "❄️"),
    77: ("Snow Grains", "❄️"),
    80: ("Light Showers", "🌦️"),
    81: ("Showers", "🌧️"),
    82: ("Heavy Showers", "⛈️"),
    85: ("Snow Showers", "🌨️"),
    86: ("Heavy Snow Showers", "❄️"),
    95: ("Thunderstorm", "⛈️"),
    96: ("Thunderstorm + Hail", "⛈️"),
    99: ("Severe Thunderstorm", "⛈️"),
}

# ─── API ─────────────────────────────────────────────────────


def search_cities(query: str, count: int = 6) -> list[dict]:
    if not query or len(query) < 2:
        return []
    try:
        r = requests.get(
            "https://geocoding-api.open-meteo.com/v1/search",
            params={"name": query, "count": count, "language": "en", "format": "json"},
            timeout=5,
        )
        r.raise_for_status()
        return r.json().get("results") or []
    except Exception:
        return []


def fetch_weather(lat: float, lon: float) -> dict | None:
    try:
        r = requests.get(
            "https://api.open-meteo.com/v1/forecast",
            params={
                "latitude": lat,
                "longitude": lon,
                "current": (
                    "temperature_2m,relative_humidity_2m,apparent_temperature,"
                    "weather_code,wind_speed_10m,wind_direction_10m,"
                    "precipitation,surface_pressure"
                ),
                "hourly": "temperature_2m,relative_humidity_2m,precipitation_probability,wind_speed_10m",
                "daily": (
                    "weather_code,temperature_2m_max,temperature_2m_min,"
                    "precipitation_sum,wind_speed_10m_max,sunrise,sunset"
                ),
                "timezone": "auto",
                "forecast_days": 7,
            },
            timeout=10,
        )
        r.raise_for_status()
        return r.json()
    except Exception:
        return None


# ─── HELPERS ─────────────────────────────────────────────────


def wind_direction_label(deg: float) -> str:
    return ["N", "NE", "E", "SE", "S", "SW", "W", "NW"][round(deg / 45) % 8]


def render_metric_card(label: str, value: str, unit: str = "", sub: str = "") -> str:
    sub_html = f'<div class="metric-sub">{sub}</div>' if sub else ""
    return f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}<span class="metric-unit">{unit}</span></div>
        {sub_html}
    </div>
    """


def format_suggestion_label(r: dict) -> str:
    parts = [r["name"]]
    if r.get("admin1"):
        parts.append(r["admin1"])
    if r.get("country"):
        parts.append(r["country"])
    return "  ·  ".join(parts)


# ─── CHARTS ──────────────────────────────────────────────────

_CHART_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="DM Sans", color="#3a6080", size=11),
    margin=dict(l=0, r=0, t=28, b=0),
    hovermode="x unified",
    hoverlabel=dict(
        bgcolor="#0c1524",
        bordercolor="rgba(74,158,255,0.3)",
        font=dict(family="DM Sans", color="#c0d4e8"),
    ),
)


def _xaxis(fmt="%a %H:%M"):
    return dict(
        gridcolor="rgba(255,255,255,0.03)",
        zeroline=False,
        tickformat=fmt,
        tickfont=dict(size=10),
    )


def _yaxis(**kw):
    return dict(gridcolor="rgba(255,255,255,0.03)", zeroline=False, **kw)


def make_hourly_chart(hourly: dict) -> go.Figure:
    times = pd.to_datetime(hourly["time"])
    now = datetime.now()
    mask = (times >= now) & (times <= now + timedelta(hours=48))
    idx = [i for i, v in enumerate(mask) if v]

    times_f = times[mask]
    temp_f = [hourly["temperature_2m"][i] for i in idx]
    humid_f = [hourly["relative_humidity_2m"][i] for i in idx]
    precip_f = [hourly["precipitation_probability"][i] for i in idx]

    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=times_f,
            y=temp_f,
            name="Temperature °C",
            line=dict(color="#4a9eff", width=2.5, shape="spline"),
            fill="tozeroy",
            fillcolor="rgba(74,158,255,0.05)",
            hovertemplate="<b>%{y:.1f}°C</b><br>%{x|%a %H:%M}<extra></extra>",
        )
    )
    fig.add_trace(
        go.Scatter(
            x=times_f,
            y=humid_f,
            name="Humidity %",
            line=dict(color="#4adfbe", width=1.8, shape="spline", dash="dot"),
            yaxis="y2",
            hovertemplate="<b>%{y}%%</b> humidity<extra></extra>",
        )
    )
    fig.add_trace(
        go.Bar(
            x=times_f,
            y=precip_f,
            name="Precip. Prob %",
            marker_color="rgba(100,160,255,0.15)",
            yaxis="y2",
            hovertemplate="<b>%{y}%%</b> rain chance<extra></extra>",
        )
    )
    fig.update_layout(
        **_CHART_LAYOUT,
        legend=dict(
            orientation="h",
            y=1.09,
            x=0,
            bgcolor="rgba(0,0,0,0)",
            font=dict(size=11, color="#3a6080"),
        ),
        xaxis=_xaxis(),
        yaxis=_yaxis(
            ticksuffix="°",
            title="Temperature",
            title_font=dict(size=11, color="#3a6080"),
        ),
        yaxis2=dict(
            overlaying="y",
            side="right",
            range=[0, 120],
            gridcolor="rgba(0,0,0,0)",
            zeroline=False,
            ticksuffix="%",
            title="%",
            title_font=dict(size=11, color="#3aaaa0"),
        ),
    )
    return fig


def make_wind_chart(hourly: dict) -> go.Figure:
    times = pd.to_datetime(hourly["time"])
    now = datetime.now()
    mask = (times >= now) & (times <= now + timedelta(hours=48))
    idx = [i for i, v in enumerate(mask) if v]

    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=times[mask],
            y=[hourly["wind_speed_10m"][i] for i in idx],
            name="Wind km/h",
            line=dict(color="#f0a050", width=2.5, shape="spline"),
            fill="tozeroy",
            fillcolor="rgba(240,160,80,0.05)",
            hovertemplate="<b>%{y:.1f} km/h</b><br>%{x|%a %H:%M}<extra></extra>",
        )
    )
    fig.update_layout(
        **_CHART_LAYOUT,
        showlegend=False,
        xaxis=_xaxis(),
        yaxis=_yaxis(ticksuffix=" km/h"),
    )
    return fig


def make_daily_chart(daily: dict) -> go.Figure:
    dates = [
        datetime.strptime(d, "%Y-%m-%d").strftime("%a %b %d") for d in daily["time"]
    ]
    fig = go.Figure()
    fig.add_trace(
        go.Bar(
            name="High °C",
            x=dates,
            y=daily["temperature_2m_max"],
            marker_color="rgba(74,158,255,0.68)",
            marker_line_width=0,
            hovertemplate="<b>%{y:.1f}°C</b><extra>High</extra>",
        )
    )
    fig.add_trace(
        go.Bar(
            name="Low °C",
            x=dates,
            y=daily["temperature_2m_min"],
            marker_color="rgba(74,158,255,0.22)",
            marker_line_width=0,
            hovertemplate="<b>%{y:.1f}°C</b><extra>Low</extra>",
        )
    )
    fig.add_trace(
        go.Scatter(
            name="Precip mm",
            x=dates,
            y=daily["precipitation_sum"],
            line=dict(color="#4adfbe", width=2.2, shape="spline"),
            yaxis="y2",
            mode="lines+markers",
            marker=dict(size=5, color="#4adfbe"),
            hovertemplate="<b>%{y:.1f} mm</b><extra>Precip</extra>",
        )
    )
    fig.update_layout(
        **_CHART_LAYOUT,
        barmode="group",
        bargap=0.28,
        bargroupgap=0.08,
        legend=dict(
            orientation="h",
            y=1.09,
            bgcolor="rgba(0,0,0,0)",
            font=dict(size=11, color="#3a6080"),
        ),
        xaxis=_xaxis("%a %b %d"),
        yaxis=_yaxis(ticksuffix="°"),
        yaxis2=dict(
            overlaying="y",
            side="right",
            gridcolor="rgba(0,0,0,0)",
            zeroline=False,
            ticksuffix=" mm",
        ),
    )
    return fig


# ─── RENDER SECTIONS ─────────────────────────────────────────


def render_forecast_row(daily: dict):
    cols = st.columns(7)
    for i, col in enumerate(cols):
        date = datetime.strptime(daily["time"][i], "%Y-%m-%d")
        label = "Today" if i == 0 else ("Tomorrow" if i == 1 else date.strftime("%a"))
        _, emoji = WMO_CODES.get(daily["weather_code"][i], ("—", "🌡️"))
        hi = daily["temperature_2m_max"][i]
        lo = daily["temperature_2m_min"][i]
        with col:
            st.markdown(
                f"""
            <div class="forecast-card">
                <div class="forecast-day">{label}</div>
                <span class="forecast-emoji">{emoji}</span>
                <div class="forecast-high">{hi:.0f}°</div>
                <div class="forecast-low">{lo:.0f}°</div>
            </div>
            """,
                unsafe_allow_html=True,
            )


# ─── MAIN ─────────────────────────────────────────────────────


def main():
    if "selected_city" not in st.session_state:
        st.session_state.selected_city = None
    if "suggestions" not in st.session_state:
        st.session_state.suggestions = []
    if "last_query" not in st.session_state:
        st.session_state.last_query = ""

    # ── Header ──────────────────────────────────────────────
    col_brand, _ = st.columns([1, 2])
    with col_brand:
        st.markdown(
            """
        <div style="padding: 0.25rem 0 2rem 0;">
            <div class="hero-eyebrow">Weather Intelligence</div>
            <div class="hero-title">Atmos</div>
            <div class="hero-sub">Real-time atmospheric data, beautifully presented.</div>
        </div>
        """,
            unsafe_allow_html=True,
        )

    # ── Search ───────────────────────────────────────────────
    search_col, btn_col = st.columns([5, 1])

    with search_col:
        typed = st.text_input(
            "city",
            placeholder="Search a city — London, Tokyo, São Paulo…",
            key="city_input",
            label_visibility="collapsed",
        )

    with btn_col:
        go_btn = st.button("Search →", width="stretch")

    # Fetch suggestions on every keystroke change
    if typed and typed != st.session_state.last_query and not go_btn:
        st.session_state.suggestions = search_cities(typed, count=6)
        st.session_state.last_query = typed
    elif not typed:
        st.session_state.suggestions = []
        st.session_state.last_query = ""

    # Render suggestion dropdown
    if st.session_state.suggestions and not go_btn:
        st.markdown(
            """<div class="suggestions-box">
            <div class="sugg-header">Suggestions</div>
        """,
            unsafe_allow_html=True,
        )

        for result in st.session_state.suggestions:
            label = format_suggestion_label(result)
            st.markdown('<div class="suggestion-btn">', unsafe_allow_html=True)
            if st.button(f"📍  {label}", key=f"sugg_{result['id']}", width="stretch"):
                st.session_state.selected_city = result
                st.session_state.suggestions = []
                st.session_state.last_query = label
                st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

    # Resolve final location
    if go_btn and typed.strip():
        results = search_cities(typed.strip(), count=1)
        if results:
            st.session_state.selected_city = results[0]
            st.session_state.suggestions = []
        else:
            st.markdown(
                f'<div class="error-box">⚠️ City <b>"{typed}"</b> not found. Try a different spelling or add the country name.</div>',
                unsafe_allow_html=True,
            )
            return

    location = st.session_state.selected_city
    if not location:
        default = search_cities("London", count=1)
        if default:
            st.session_state.selected_city = default[0]
            location = default[0]
        else:
            st.markdown(
                '<div class="error-box">⚠️ Could not load default city. Check your network connection.</div>',
                unsafe_allow_html=True,
            )
            return

    lat = location["latitude"]
    lon = location["longitude"]
    city = location["name"]
    country = location.get("country", "")
    timezone = location.get("timezone", "")

    with st.spinner(""):
        data = fetch_weather(lat, lon)

    if not data:
        st.markdown(
            '<div class="error-box">⚠️ Weather data is currently unavailable. Please try again in a moment.</div>',
            unsafe_allow_html=True,
        )
        return

    current = data["current"]
    hourly = data["hourly"]
    daily = data["daily"]

    temp = current["temperature_2m"]
    feels = current["apparent_temperature"]
    humidity = current["relative_humidity_2m"]
    wind_spd = current["wind_speed_10m"]
    wind_dir = current["wind_direction_10m"]
    pressure = current["surface_pressure"]
    precip = current["precipitation"]
    condition, emoji = WMO_CODES.get(current["weather_code"], ("Unknown", "🌡️"))
    now_str = datetime.now().strftime("%A, %B %d  ·  %H:%M")

    # ── Hero card ────────────────────────────────────────────
    hi_range = max(daily["temperature_2m_max"])
    lo_range = min(daily["temperature_2m_min"])

    st.markdown(
        f"""
    <div class="weather-hero">
        <div style="display:flex; justify-content:space-between; align-items:flex-start; flex-wrap:wrap; gap:1.5rem;">
            <div>
                <div class="location-name">📍 {city}, {country}</div>
                <div class="weather-desc">{now_str}  ·  {timezone}</div>
                <div style="display:flex; align-items:flex-end; gap:1rem; margin-top:1.4rem;">
                    <div class="temp-display">{temp:.0f}°</div>
                    <div style="padding-bottom:1.1rem;">
                        <div style="font-size:1.25rem; color:#7eb8f7; line-height:1.2;">{emoji} {condition}</div>
                        <div style="font-size:0.83rem; color:#2e5070; margin-top:0.3rem;">Feels like {feels:.0f}°C</div>
                    </div>
                </div>
            </div>
            <div style="text-align:right; padding-top:0.4rem;">
                <div style="font-size:0.65rem; color:#2e5070; text-transform:uppercase; letter-spacing:0.16em; margin-bottom:0.4rem;">Weekly Range</div>
                <div style="font-family:'Syne',sans-serif; font-size:1.6rem; font-weight:700; color:#c4d6ec; letter-spacing:-0.01em;">
                    {lo_range:.0f}° – {hi_range:.0f}°
                </div>
                <div style="font-size:0.75rem; color:#2e5070; margin-top:0.3rem;">
                    {daily["time"][0]} → {daily["time"][-1]}
                </div>
            </div>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    # ── Metric cards ─────────────────────────────────────────
    st.markdown(
        '<p class="section-label">Current Conditions</p>', unsafe_allow_html=True
    )
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.markdown(
            render_metric_card("Humidity", str(humidity), "%", "Relative humidity"),
            unsafe_allow_html=True,
        )
    with m2:
        st.markdown(
            render_metric_card(
                "Wind Speed",
                f"{wind_spd:.1f}",
                " km/h",
                f"Dir: {wind_direction_label(wind_dir)} ({wind_dir:.0f}°)",
            ),
            unsafe_allow_html=True,
        )
    with m3:
        st.markdown(
            render_metric_card(
                "Pressure", f"{pressure:.0f}", " hPa", "Surface pressure"
            ),
            unsafe_allow_html=True,
        )
    with m4:
        st.markdown(
            render_metric_card("Precipitation", f"{precip:.1f}", " mm", "Current hour"),
            unsafe_allow_html=True,
        )

    # ── 7-day forecast ───────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<p class="section-label">7-Day Forecast</p>', unsafe_allow_html=True)
    render_forecast_row(daily)

    # ── Charts ───────────────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(
        '<p class="section-label">Analytics &amp; Trends</p>', unsafe_allow_html=True
    )

    chart_cfg = dict(width="stretch", config={"displayModeBar": False})
    tab1, tab2, tab3 = st.tabs(
        ["🌡  Temperature & Rain", "💨  Wind Speed", "📊  Daily Overview"]
    )

    with tab1:
        st.markdown("<div style='margin-top:0.7rem;'>", unsafe_allow_html=True)
        st.plotly_chart(make_hourly_chart(hourly), **chart_cfg)
        st.markdown("</div>", unsafe_allow_html=True)

    with tab2:
        st.markdown("<div style='margin-top:0.7rem;'>", unsafe_allow_html=True)
        st.plotly_chart(make_wind_chart(hourly), **chart_cfg)
        st.markdown("</div>", unsafe_allow_html=True)

    with tab3:
        st.markdown("<div style='margin-top:0.7rem;'>", unsafe_allow_html=True)
        st.plotly_chart(make_daily_chart(daily), **chart_cfg)
        st.markdown("</div>", unsafe_allow_html=True)

    # ── Footer ───────────────────────────────────────────────
    st.markdown(
        """
    <div style="margin-top:4rem; padding-top:1.5rem;
                border-top: 1px solid rgba(74,158,255,0.07);
                display:flex; justify-content:space-between; align-items:center;
                flex-wrap:wrap; gap:0.5rem;">
        <span style="font-family:'Syne',sans-serif; font-size:0.85rem;
                     font-weight:700; color:#1a3050; letter-spacing:0.06em;">ATMOS</span>
        <span style="font-size:0.72rem; color:#1a3050; letter-spacing:0.06em;">
            Powered by Open-Meteo · Free &amp; Open Source · No API key required
        </span>
    </div>
    """,
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
