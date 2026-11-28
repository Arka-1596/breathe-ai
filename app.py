import html
import hashlib
import json

import streamlit as st
import pandas as pd
import plotly.graph_objects as go

from styles import load_styles
from animations import load_animations

from air_quality import (
    search_city,
    get_air_quality,
    classify_aqi,
    lowest_aqi_window
)

from ai_engine import (
    generate_response,
    generate_daily_plan,
    generate_community_plan
)

from impact import (
    EMISSION_FACTORS,
    calculate_impact
)


# =====================================================
# APPLICATION CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Breathe — Environmental Intelligence",
    page_icon="🌬️",
    layout="wide",
    initial_sidebar_state="expanded"
)

load_styles()
load_animations()


# =====================================================
# DESIGN COMPONENTS
# =====================================================

def render(content):

    # Render HTML directly rather than through Markdown.
    # This fixes the raw HTML appearing in the old hero.

    st.html(content)


def escape(value):

    return html.escape(str(value))


ICONS = {

    "calendar": '''
        <rect x="3" y="5" width="18" height="16" rx="2"/>
        <path d="M16 3v4M8 3v4M3 10h18"/>
        <path d="M8 15h2M14 15h2"/>
    ''',

    "home": '''
        <path d="m3 10 9-7 9 7v10a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1z"/>
        <path d="M9 21v-8h6v8"/>
    ''',

    "leaf": '''
        <path d="M20 3c-8 0-15 3-15 11a6 6 0 0 0 6 6c8 0 11-8 9-17Z"/>
        <path d="M3 21 15 9"/>
    ''',

    "users": '''
        <circle cx="9" cy="7" r="4"/>
        <path d="M2 21v-3a5 5 0 0 1 5-5h4a5 5 0 0 1 5 5v3"/>
        <path d="M17 4a4 4 0 0 1 0 8M18 14a5 5 0 0 1 4 5v2"/>
    ''',

    "sparkles": '''
        <path d="m12 3 2.5 6.5L21 12l-6.5 2.5L12 21l-2.5-6.5L3 12l6.5-2.5Z"/>
        <path d="M5 3v4M3 5h4M19 17v4M17 19h4"/>
    ''',

    "wind": '''
        <path d="M3 8h13a3 3 0 1 0-3-3"/>
        <path d="M2 12h18a2 2 0 1 1-2 2"/>
        <path d="M3 16h9a3 3 0 1 1-3 3"/>
    '''

}


def icon(name, size=23):

    return f'''
    <svg
        xmlns="http://www.w3.org/2000/svg"
        width="{size}"
        height="{size}"
        viewBox="0 0 24 24"
        fill="none"
        stroke="currentColor"
        stroke-width="1.6"
        stroke-linecap="round"
        stroke-linejoin="round"
        aria-hidden="true">
        {ICONS.get(name, "")}
    </svg>
    '''


def section(number, title, description=""):

    render(f'''
    <div class="section-kicker">{escape(number)}</div>
    <div class="section-title">{escape(title)}</div>
    <div class="section-description">
        {escape(description)}
    </div>
    ''')


def ai_output(content):

    if content:

        with st.container(border=True):

            render('''
            <div class="ai-label">
                ✦ BREATHE INTELLIGENCE
            </div>
            ''')

            st.markdown(content)

            st.caption(
                "AI-generated guidance. "
                "Verify important recommendations "
                "against official local advisories."
            )


def run_ai(function, *args):

    try:

        with st.spinner("Breathe is preparing your recommendations..."):

            result = function(*args)

        if not result:

            raise RuntimeError("Empty AI response")

        return result

    except Exception as error:

        st.error(
            "The AI service could not complete this request. "
            "Check the Gemini API key, model name and API quota."
        )

        if st.sidebar.toggle(
            "Show diagnostic details",
            key="debug_" + str(
                hashlib.sha256(
                    str(error).encode()
                ).hexdigest()[:8]
            )
        ):

            st.code(type(error).__name__)

        return None


# =====================================================
# SESSION MANAGEMENT
# =====================================================

defaults = {

    "navigation": "Overview",
    "messages": [],
    "daily_plan": "",
    "indoor_plan": "",
    "community_plan": "",
    "impact_explanation": "",
    "context_signature": ""

}


for key, value in defaults.items():

    if key not in st.session_state:

        st.session_state[key] = value


def navigate(page):

    st.session_state.navigation = page


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    render(f'''
    <div class="brand">

        <div class="brand-symbol">
            {icon("wind", 29)}
        </div>

        <div>
            <div class="brand-name">breathe.</div>
            <div class="brand-caption">
                Environmental intelligence
            </div>
        </div>

    </div>
    ''')

    render('''
    <div class="sidebar-section">
        01 / YOUR LOCATION
    </div>
    ''')

    city = st.text_input(
        "Search your city",
        value="Kolkata",
        placeholder="Search a city..."
    )

    if not city.strip():

        st.warning("Enter a city name.")
        st.stop()

    try:

        cities = search_city(city.strip())

    except Exception:

        st.error("Location service is unavailable.")
        st.stop()

    if not cities:

        st.warning("No matching cities found.")
        st.stop()

    def city_label(item):

        return ", ".join(
            str(item.get(k, ""))
            for k in ["name", "admin1", "country"]
            if item.get(k)
        )

    location = st.selectbox(
        "Select location",
        cities,
        format_func=city_label
    )

    st.divider()

    render('''
    <div class="sidebar-section">
        02 / HOUSEHOLD PROFILE
    </div>
    ''')

    household = st.number_input(
        "Household members",
        min_value=1,
        max_value=30,
        value=4
    )

    groups = st.multiselect(
        "Household age groups",
        ["Children", "Adults", "Older adults"],
        default=["Adults"]
    )

    lifestyle = st.selectbox(
        "Daily lifestyle",
        [
            "Student",
            "Office worker",
            "Work from home",
            "Outdoor worker",
            "Retired",
            "Mixed household"
        ]
    )

    st.divider()

    render('''
    <div class="sidebar-section">
        03 / DAILY MOBILITY
    </div>
    ''')

    transport = st.selectbox(
        "Primary transportation",
        list(EMISSION_FACTORS.keys())
    )

    distance = st.number_input(
        "Daily travel distance (km)",
        min_value=0.0,
        max_value=300.0,
        value=15.0,
        step=1.0
    )

    st.divider()

    render('''
    <div class="sidebar-section">
        04 / PERSONAL PREFERENCES
    </div>
    ''')

    budget = st.selectbox(
        "Monthly clean-air budget",
        [
            "No additional spending",
            "Below ₹500",
            "₹500–₹2,000",
            "Above ₹2,000"
        ]
    )

    language = st.selectbox(
        "AI response language",
        ["English", "Hindi", "Bengali"]
    )

    st.caption(
        "Your selected profile is used in AI requests. "
        "Avoid entering sensitive personal information."
    )

    st.divider()

    if st.button(
        "Refresh environmental data",
        use_container_width=True
    ):

        get_air_quality.clear()
        st.rerun()

    st.caption("BREATHE / VERSION 2.0")


# =====================================================
# ENVIRONMENTAL DATA
# =====================================================

try:

    current, forecast = get_air_quality(
        location["latitude"],
        location["longitude"]
    )

except Exception:

    st.error(
        "Environmental data is temporarily unavailable. "
        "Please refresh the application."
    )

    st.stop()


aqi = current.get("us_aqi")
pm25 = current.get("pm2_5")
pm10 = current.get("pm10")

category, _ = classify_aqi(aqi)

best_window = lowest_aqi_window(forecast)

location_name = city_label(location)


context = {

    "location": location_name,

    "data_source":
        "Open-Meteo / CAMS modeled estimates",

    "observation_time": current.get("time"),

    "aqi_standard": "US AQI",

    "current_aqi": aqi,

    "category": category,

    "pm2_5_ug_m3": pm25,

    "pm10_ug_m3": pm10,

    "lowest_forecast_aqi_hour": best_window,

    "hourly_forecast": forecast[
        ["time", "us_aqi", "pm2_5"]
    ].to_dict(orient="records"),

    "household_size": household,

    "age_groups": groups,

    "transportation": transport,

    "daily_distance_km": distance,

    "lifestyle": lifestyle,

    "budget": budget,

    "language": language

}


signature = hashlib.sha256(

    json.dumps(
        context,
        sort_keys=True,
        default=str
    ).encode()

).hexdigest()


if st.session_state.context_signature != signature:

    for key in [
        "daily_plan",
        "indoor_plan",
        "community_plan",
        "impact_explanation"
    ]:

        st.session_state[key] = ""

    st.session_state.messages = []

    st.session_state.context_signature = signature


# =====================================================
# HERO ILLUSTRATION
# =====================================================

# Lightweight vector artwork.
# No JPG files, large media files or external images.

HERO_ART = """
<svg
    xmlns="http://www.w3.org/2000/svg"
    viewBox="0 0 560 260"
    width="100%"
    height="100%"
    preserveAspectRatio="xMidYMax slice">

    <circle cx="420" cy="72" r="54"
        fill="#F4EBD1" opacity=".85"/>

    <path
        d="M0 190 Q100 110 210 175 T400 145 T600 175 V260 H0Z"
        fill="#C0D0B8"/>

    <path
        d="M0 210 Q130 145 250 200 T600 180 V260 H0Z"
        fill="#A4BDA1"/>

    <g fill="#91AE91" opacity=".8">
        <rect x="120" y="125" width="25" height="75"/>
        <rect x="150" y="105" width="35" height="95"/>
        <rect x="192" y="139" width="28" height="61"/>
        <rect x="227" y="118" width="34" height="82"/>
        <rect x="269" y="151" width="25" height="49"/>
        <rect x="301" y="108" width="33" height="92"/>
        <rect x="343" y="135" width="27" height="65"/>
        <rect x="378" y="145" width="30" height="55"/>
    </g>

    <g stroke="#527B61"
        stroke-width="2.4"
        fill="none"
        opacity=".75">

        <path d="M100 204H440"/>
        <path d="M115 204V164L270 95L425 164V204"/>
        <path d="M115 164H425"/>
        <path d="M115 164L155 204L195 130L235 204L270 95L305 204L345 130L385 204L425 164"/>
        <path d="M195 130V204M345 130V204"/>

    </g>

    <g fill="#769C7B">
        <circle cx="52" cy="195" r="29"/>
        <circle cx="77" cy="205" r="21"/>
        <circle cx="455" cy="198" r="36"/>
        <circle cx="500" cy="185" r="46"/>
        <circle cx="540" cy="202" r="32"/>
    </g>

    <path d="M0 231Q180 200 340 235T560 218V260H0Z"
        fill="#78977A"/>

    <path d="M0 249Q200 220 380 250T560 240V260H0Z"
        fill="#587F63"/>

    <g stroke="#E6ECDD"
        stroke-width="1.5"
        opacity=".6">
        <path d="M80 236h75"/>
        <path d="M240 243h100"/>
        <path d="M390 231h50"/>
    </g>

</svg>
"""


# =====================================================
# MAIN HERO
# =====================================================

render(f'''
<div class="hero">

    <div class="hero-index">
        BREATHE / EST. 2026
    </div>

    <div class="hero-art">
        {HERO_ART}
    </div>

    <div class="hero-content">

        <div class="hero-kicker">
            ENVIRONMENTAL INTELLIGENCE / 2026
        </div>

        <div class="hero-heading">
            Know your air.<br>
            Change your impact.
        </div>

        <div class="hero-description">
            Understand the air around you. Make informed
            everyday choices for your family, your
            community and the environment.
        </div>

    </div>

</div>
''')


render(f'''
<div class="location-strip">

    <span class="location-name">
        ◉ &nbsp; {escape(location_name)}
    </span>

    <span class="location-time">
        Updated estimate: {escape(current.get("time", "Unavailable"))}
    </span>

    <span class="data-label">
        Model-based data
    </span>

</div>
''')


# =====================================================
# PRIMARY NAVIGATION
# =====================================================

PAGES = [

    "Overview",
    "Daily Routine",
    "Ask Breathe",
    "Indoor Air",
    "Impact Calculator",
    "Community"

]


page = st.radio(
    "Navigation",
    PAGES,
    horizontal=True,
    key="navigation",
    label_visibility="collapsed"
)


# =====================================================
# AQI VISUAL SYSTEM
# =====================================================

def aqi_theme(value):

    if value is None:

        return (
            "#68776F",
            "#41534A",
            "Air-quality information is unavailable."
        )

    if value <= 50:

        return (
            "#56835A",
            "#2F6345",
            "Air quality is generally satisfactory."
        )

    if value <= 100:

        return (
            "#A28E42",
            "#82702F",
            "Air quality is acceptable for most people. "
            "Unusually sensitive people may need precautions."
        )

    if value <= 150:

        return (
            "#BE8545",
            "#A56A2D",
            "Sensitive groups may experience health effects."
        )

    if value <= 200:

        return (
            "#BB5948",
            "#994036",
            "Air pollution is elevated. Reduce prolonged "
            "or strenuous outdoor activity."
        )

    if value <= 300:

        return (
            "#85618D",
            "#64446D",
            "Health risks are increased for everyone. "
            "Limit outdoor exertion."
        )

    return (
        "#83404D",
        "#632B38",
        "Hazardous pollution conditions. "
        "Follow official emergency air-quality guidance."
    )


def render_aqi():

    color1, color2, description = aqi_theme(aqi)

    value = (
        f"{aqi:.0f}"
        if aqi is not None
        else "N/A"
    )

    render(f'''
    <div class="aqi-card"
        style="background:linear-gradient(
            135deg,{color1},{color2}
        );">

        <div class="aqi-label">
            US Air Quality Index
        </div>

        <div class="aqi-reading">

            <div class="aqi-number">{value}</div>

            <span class="aqi-status">
                {escape(category)}
            </span>

        </div>

        <div class="aqi-description">
            {escape(description)}
        </div>

        <div class="aqi-scale">

            <div class="aqi-segment" style="background:#9BCC91"></div>
            <div class="aqi-segment" style="background:#E7D874"></div>
            <div class="aqi-segment" style="background:#EBA35F"></div>
            <div class="aqi-segment" style="background:#EA8679"></div>
            <div class="aqi-segment" style="background:#B98AC4"></div>
            <div class="aqi-segment" style="background:#743D55"></div>

        </div>

        <div class="scale-caption">
            <span>GOOD</span>
            <span>HAZARDOUS</span>
        </div>

    </div>
    ''')


def pollutant_card(name, value):

    display = (
        f"{value:.1f}"
        if value is not None
        else "N/A"
    )

    render(f'''
    <div class="pollutant-card">

        <div class="pollutant-name">
            {escape(name)}
        </div>

        <div class="pollutant-value">
            {display}
        </div>

        <div class="pollutant-unit">
            µg/m³ · Modeled concentration
        </div>

    </div>
    ''')


# =====================================================
# CHART DESIGN
# =====================================================

def forecast_chart(metric):

    options = {

        "Air quality index": (
            "us_aqi",
            "US AQI",
            "#285B48"
        ),

        "PM2.5": (
            "pm2_5",
            "µg/m³",
            "#AD7053"
        ),

        "PM10": (
            "pm10",
            "µg/m³",
            "#748971"
        )

    }

    column, units, color = options[metric]

    data = forecast.dropna(subset=[column])

    fig = go.Figure()

    fig.add_trace(

        go.Scatter(

            x=data["time"],

            y=data[column],

            mode="lines",

            line=dict(
                color=color,
                width=3
            ),

            fill="tozeroy",

            fillcolor="rgba(116,151,111,0.15)",

            hovertemplate=(
                "%{x|%d %b, %I:%M %p}"
                "<br>%{y:.1f} "
                + units
                + "<extra></extra>"
            ),

            name=metric

        )

    )

    if not data.empty:

        minimum = data.loc[data[column].idxmin()]

        fig.add_trace(

            go.Scatter(

                x=[minimum["time"]],

                y=[minimum[column]],

                mode="markers",

                marker=dict(
                    color=color,
                    size=9,
                    line=dict(
                        color="#FFFFFF",
                        width=2
                    )
                ),

                hovertemplate=(
                    "Lowest forecast value: "
                    "%{y:.1f}<extra></extra>"
                ),

                showlegend=False

            )

        )

    fig.update_layout(

        height=300,

        margin=dict(
            l=5,
            r=12,
            t=15,
            b=5
        ),

        paper_bgcolor="rgba(0,0,0,0)",

        plot_bgcolor="rgba(0,0,0,0)",

        showlegend=False,

        font=dict(
            family="DM Sans, Arial",
            size=11,
            color="#718075"
        ),

        hovermode="x unified",

        xaxis=dict(
            showgrid=False,
            tickformat="%H:%M\n%d %b",
            nticks=7,
            fixedrange=True,
            showline=False
        ),

        yaxis=dict(
            title=units,
            rangemode="tozero",
            gridcolor="#E3E8DF",
            zeroline=False,
            fixedrange=True
        )

    )

    return fig


# =====================================================
# PAGE 01 — OVERVIEW
# =====================================================

if page == "Overview":

    section(
        "01 / Environmental overview",
        "The air around you.",
        "Understand today's pollution levels and "
        "the conditions expected over the next 24 hours."
    )

    left, right = st.columns(
        [1, 1.75],
        gap="medium"
    )

    with left:

        render_aqi()

        p1, p2 = st.columns(2)

        with p1:

            pollutant_card("PM2.5", pm25)

        with p2:

            pollutant_card("PM10", pm10)

    with right:

        with st.container(border=True):

            title_col, select_col = st.columns(
                [1.4, 1]
            )

            with title_col:

                render('''
                <div class="card-label">
                    FORECAST / NEXT 24 HOURS
                </div>
                <div class="section-title"
                    style="font-size:24px">
                    Air quality outlook
                </div>
                ''')

            with select_col:

                metric = st.selectbox(
                    "Forecast variable",
                    [
                        "Air quality index",
                        "PM2.5",
                        "PM10"
                    ],
                    label_visibility="collapsed"
                )

            st.plotly_chart(

                forecast_chart(metric),

                use_container_width=True,

                config={
                    "displayModeBar": False,
                    "responsive": True
                }

            )

    info1, info2 = st.columns(2)

    with info1:

        render(f'''
        <div class="advisory">

            <div class="advisory-kicker">
                01 / RELATIVELY LOWER EXPOSURE
            </div>

            <div class="advisory-title">
                {escape(best_window)}
            </div>

            <div class="advisory-body">
                The lowest forecast AQI hour in the
                displayed period. Lower pollution
                does not necessarily mean safe air.
            </div>

        </div>
        ''')

    with info2:

        _, _, description = aqi_theme(aqi)

        warning_class = (
            "danger"
            if aqi is not None and aqi > 200
            else "warning"
            if aqi is not None and aqi > 100
            else ""
        )

        render(f'''
        <div class="advisory {warning_class}">

            <div class="advisory-kicker">
                02 / HEALTH ADVISORY
            </div>

            <div class="advisory-title">
                {escape(category)}
            </div>

            <div class="advisory-body">
                {escape(description)}
                Follow official local pollution advisories.
            </div>

        </div>
        ''')

    st.caption(
        "Source: Open-Meteo / CAMS. "
        "Model estimates, not local monitoring station readings. "
        "US AQI differs from India's CPCB AQI."
    )

    section(
        "02 / TAKE ACTION",
        "Small choices. Meaningful change.",
        "Explore practical tools designed around "
        "your household and everyday lifestyle."
    )

    features = [

        (
            "01",
            "calendar",
            "Daily Routine",
            "Personalized activities for your "
            "morning, afternoon and evening."
        ),

        (
            "02",
            "home",
            "Indoor Air",
            "Practical and affordable ways "
            "to improve your indoor environment."
        ),

        (
            "03",
            "leaf",
            "Impact Calculator",
            "Understand the environmental "
            "impact of your travel choices."
        ),

        (
            "04",
            "users",
            "Community",
            "Build collective clean-air "
            "action plans for your community."
        )

    ]

    cols = st.columns(4)

    for col, feature in zip(cols, features):

        number, symbol, title, description = feature

        with col:

            with st.container(border=True):

                render(f'''
                <div class="feature-number">
                    TOOL / {number}
                </div>

                <div class="feature-icon">
                    {icon(symbol)}
                </div>

                <div class="feature-title">
                    {escape(title)}
                </div>

                <div class="feature-description">
                    {escape(description)}
                </div>
                ''')

                st.button(

                    "Explore  ↗",

                    key=f"feature_{number}",

                    use_container_width=True,

                    on_click=navigate,

                    args=(title,)

                )

    st.write("")

    with st.container(border=True):

        c1, c2 = st.columns([3, 1])

        with c1:

            render(f'''
            <div class="card-label">
                {icon("sparkles", 14)}
                &nbsp; GENERATIVE INTELLIGENCE
            </div>

            <div class="section-title">
                Meet Breathe, your clean-air companion.
            </div>

            <div class="section-description">
                Ask anything about your local air quality,
                daily routine, indoor environment
                or sustainable lifestyle choices.
            </div>
            ''')

        with c2:

            st.write("")

            st.button(

                "Start a conversation  ↗",

                type="primary",

                use_container_width=True,

                on_click=navigate,

                args=("Ask Breathe",)

            )


# =====================================================
# PAGE 02 — DAILY ROUTINE
# =====================================================

elif page == "Daily Routine":

    section(
        "02 / Personalized intelligence",
        "A better day begins here.",
        "Build a low-exposure, low-emission daily "
        "routine tailored to your household."
    )

    main, summary = st.columns(
        [2, 1],
        gap="medium"
    )

    with summary:

        with st.container(border=True):

            render('''
            <div class="card-label">
                ACTIVE PERSONALIZATION
            </div>

            <div class="section-title"
                style="font-size:23px">
                Your lifestyle
            </div>
            ''')

            st.write(f"**Location:** {location_name}")
            st.write(f"**Household:** {household} people")
            st.write(f"**Lifestyle:** {lifestyle}")
            st.write(f"**Transport:** {transport}")
            st.write(f"**Budget:** {budget}")
            st.write(f"**Language:** {language}")

        render_aqi()

    with main:

        with st.container(border=True):

            render('''
            <div class="ai-label">
                ✦ POWERED BY GENERATIVE AI
            </div>

            <div class="section-title">
                Design your clean-air routine
            </div>

            <div class="section-description">
                Breathe uses your selected preferences
                and local air-quality forecast to
                create personalized recommendations.
            </div>
            ''')

            wake_time = st.time_input(
                "Usual waking time",
                value=pd.Timestamp("07:00").time()
            )

            commute_time = st.time_input(
                "Usual departure time",
                value=pd.Timestamp("09:00").time()
            )

            outdoor_activity = st.selectbox(

                "Daily outdoor activity",

                [
                    "Minimal",
                    "Walking",
                    "Running or exercise",
                    "Outdoor work",
                    "School or college commute"
                ]

            )

            if st.button(

                "Generate my daily routine  ✦",

                type="primary",

                use_container_width=True

            ):

                st.session_state.daily_plan = ""

                result = run_ai(

                    generate_daily_plan,

                    {
                        **context,

                        "wake_time": str(wake_time),

                        "commute_time": str(commute_time),

                        "outdoor_activity": outdoor_activity
                    }

                )

                if result:

                    st.session_state.daily_plan = result

        ai_output(st.session_state.daily_plan)

        if st.session_state.daily_plan:

            st.download_button(

                "Download personalized routine",

                data=st.session_state.daily_plan,

                file_name="breathe-daily-routine.md",

                use_container_width=True

            )


# =====================================================
# PAGE 03 — ASK VAYU
# =====================================================

elif page == "Ask Breathe":

    section(
        "03 / Conversational intelligence",
        "A conversation for cleaner living.",
        "Ask Breathe about air pollution, practical "
        "precautions and sustainable alternatives."
    )

    main, sidebar = st.columns(
        [2.3, 1],
        gap="medium"
    )

    selected_question = None

    with sidebar:

        with st.container(border=True):

            render(f'''
            <div class="feature-icon">
                {icon("sparkles")}
            </div>

            <div class="feature-title">
                Suggested questions
            </div>
            ''')

            suggestions = [

                "When should I ventilate my home?",

                "How can I improve indoor air without a purifier?",

                "Is outdoor exercise advisable today?",

                "What sustainable transport alternatives can I use?"

            ]

            for i, question in enumerate(suggestions):

                if st.button(

                    question,

                    key=f"suggestion_{i}",

                    use_container_width=True

                ):

                    selected_question = question

        with st.container(border=True):

            render('''
            <div class="card-label">
                CONTEXT AWARENESS
            </div>
            ''')

            st.write(f"**City:** {location['name']}")
            st.write(f"**US AQI:** {aqi}")
            st.write(f"**Language:** {language}")

            st.caption(
                "Your current household profile and "
                "pollution forecast are supplied to the AI."
            )

        if st.button(
            "Clear conversation",
            use_container_width=True
        ):

            st.session_state.messages = []
            st.rerun()

    with main:

        if not st.session_state.messages:

            with st.container(border=True):

                render(f'''
                <div style="padding:35px 16px;text-align:center">

                    <div style="color:#285B48">
                        {icon("sparkles", 48)}
                    </div>

                    <div class="section-title"
                        style="font-size:32px">
                        How can I help you breathe better?
                    </div>

                    <div class="section-description"
                        style="margin:10px auto;max-width:420px">
                        Your environmental assistant
                        understands your location,
                        household and daily preferences.
                    </div>

                </div>
                ''')

        for message in st.session_state.messages:

            with st.chat_message(message["role"]):

                st.markdown(message["content"])

        typed_question = st.chat_input(

            "Ask Breathe a question...",

            max_chars=3000

        )

        question = typed_question or selected_question

        if question:

            history = st.session_state.messages.copy()

            st.session_state.messages.append({

                "role": "user",

                "content": question

            })

            with st.chat_message("user"):

                st.markdown(question)

            with st.chat_message("assistant"):

                answer = run_ai(

                    generate_response,

                    question,

                    context,

                    history

                )

                if answer:

                    st.markdown(answer)

                    st.session_state.messages.append({

                        "role": "assistant",

                        "content": answer

                    })


# =====================================================
# PAGE 04 — INDOOR AIR
# =====================================================

elif page == "Indoor Air":

    section(
        "04 / Healthier households",
        "Make home your healthier space.",
        "Create a practical indoor air-quality improvement "
        "plan based on your home and available resources."
    )

    left, right = st.columns(
        [1, 1.2],
        gap="medium"
    )

    with left:

        with st.container(border=True):

            render('''
            <div class="card-label">
                HOUSEHOLD ENVIRONMENT
            </div>

            <div class="section-title"
                style="font-size:25px">
                Tell us about your home.
            </div>
            ''')

            home_type = st.selectbox(

                "Type of residence",

                [
                    "Apartment",
                    "Independent house",
                    "Shared room",
                    "Hostel"
                ]

            )

            ventilation = st.selectbox(

                "Ventilation arrangement",

                [
                    "Windows and balconies",
                    "Cross ventilation",
                    "Limited ventilation",
                    "Mechanical ventilation"
                ]

            )

            purifier = st.checkbox(
                "Air purifier available"
            )

            kitchen_exhaust = st.checkbox(
                "Kitchen exhaust available"
            )

            sources = st.multiselect(

                "Potential pollution sources",

                [
                    "Cooking smoke",
                    "Incense",
                    "Outdoor traffic",
                    "Dust",
                    "Tobacco smoke",
                    "Nearby construction"
                ]

            )

            if st.button(

                "Generate indoor air plan  ✦",

                type="primary",

                use_container_width=True

            ):

                st.session_state.indoor_plan = ""

                result = run_ai(

                    generate_response,

                    """
                    Create a personalized and affordable indoor
                    air-quality improvement plan.

                    Organize the answer into:

                    1. Immediate zero-cost actions.
                    2. Ventilation recommendations.
                    3. Cooking and source control.
                    4. Cleaning and filtration.
                    5. Affordable improvements.
                    6. Expected benefits and limitations.

                    Explain why each action matters.
                    Consider the outdoor air-quality forecast.
                    Do not estimate indoor AQI without sensors.
                    Do not recommend unsafe air-cleaning methods.
                    Respond in the selected language.
                    """,

                    {
                        **context,

                        "home_type": home_type,

                        "ventilation": ventilation,

                        "air_purifier": purifier,

                        "kitchen_exhaust": kitchen_exhaust,

                        "indoor_pollution_sources": sources

                    }

                )

                if result:

                    st.session_state.indoor_plan = result

    with right:

        if st.session_state.indoor_plan:

            ai_output(st.session_state.indoor_plan)

            st.download_button(

                "Download indoor air plan",

                st.session_state.indoor_plan,

                file_name="breathe-indoor-plan.md",

                use_container_width=True

            )

        else:

            with st.container(border=True):

                render(f'''
                <div class="feature-icon">
                    {icon("home")}
                </div>

                <div class="section-title">
                    A cleaner home starts with source control.
                </div>
                ''')

                st.markdown("""
                **01 — Reduce indoor pollution sources**

                Avoid indoor smoking and unnecessary
                burning of incense or candles.

                **02 — Ventilate thoughtfully**

                Consider outdoor pollution levels
                when opening windows.

                **03 — Clean without spreading dust**

                Prefer damp dusting and wet mopping.

                **04 — Use appropriate filtration**

                If available, use properly sized
                particle filtration without ozone generation.
                """)

                st.caption(
                    "These are general precautions. "
                    "Your generated plan will be "
                    "personalized to your household."
                )


# =====================================================
# PAGE 05 — IMPACT CALCULATOR
# =====================================================

elif page == "Impact Calculator":

    section(
        "05 / Environmental accountability",
        "Every kilometre matters.",
        "Explore the estimated climate impact of "
        "changing your daily transportation habits."
    )

    left, right = st.columns(
        [1, 1.6],
        gap="medium"
    )

    with left:

        with st.container(border=True):

            render('''
            <div class="card-label">
                CONFIGURE YOUR SCENARIO
            </div>

            <div class="section-title"
                style="font-size:25px">
                Change the way you travel.
            </div>
            ''')

            modes = list(EMISSION_FACTORS.keys())

            original = st.selectbox(

                "Current transportation",

                modes,

                index=modes.index(transport),

                key="original_transport"

            )

            alternative = st.selectbox(

                "Alternative transportation",

                modes,

                index=modes.index("Metro"),

                key="alternative_transport"

            )

            travel_distance = st.slider(

                "Daily total distance (km)",

                1, 300,

                max(1, min(300, int(distance)))

            )

            travel_days = st.slider(

                "Travel days per month",

                1, 31, 22

            )

            participants = st.slider(

                "Participants making the switch",

                1, 1000, 1

            )

    result = calculate_impact(

        original,

        alternative,

        travel_distance,

        travel_days,

        participants

    )

    with right:

        monthly = result["monthly_savings"]

        annual = result["annual_savings"]

        percentage = result["percentage"]

        a, b = st.columns(2)

        with a:

            st.metric(
                "Monthly CO₂ change",
                f"{-monthly:,.1f} kg"
            )

        with b:

            st.metric(
                "Annual CO₂ change",
                f"{-annual:,.1f} kg"
            )

        if monthly > 0:

            st.success(
                f"Estimated monthly CO₂ avoided: "
                f"{monthly:,.1f} kg."
            )

        elif monthly < 0:

            st.warning(
                "This alternative increases estimated "
                f"CO₂ emissions by {-monthly:,.1f} kg/month."
            )

        else:

            st.info(
                "No estimated difference in CO₂ emissions."
            )

        if percentage is not None:

            st.caption(
                f"Estimated emission reduction: "
                f"{percentage:.1f}%."
            )

        with st.container(border=True):

            render('''
            <div class="card-label">
                MONTHLY EMISSIONS COMPARISON
            </div>
            ''')

            figure = go.Figure(

                go.Bar(

                    x=[
                        f"Current: {original}",
                        f"Alternative: {alternative}"
                    ],

                    y=[
                        result["current_emissions"],
                        result["alternative_emissions"]
                    ],

                    marker=dict(
                        color=["#B87B64", "#527D5E"]
                    ),

                    text=[
                        f'{result["current_emissions"]:,.1f} kg',
                        f'{result["alternative_emissions"]:,.1f} kg'
                    ],

                    textposition="auto",

                    hovertemplate=(
                        "%{x}<br>"
                        "%{y:.1f} kg CO₂"
                        "<extra></extra>"
                    )

                )

            )

            figure.update_layout(

                height=270,

                margin=dict(
                    l=10, r=10, t=10, b=10
                ),

                paper_bgcolor="rgba(0,0,0,0)",

                plot_bgcolor="rgba(0,0,0,0)",

                font=dict(
                    family="DM Sans, Arial",
                    color="#718075"
                ),

                xaxis=dict(
                    showgrid=False,
                    fixedrange=True
                ),

                yaxis=dict(
                    title="kg CO₂/month",
                    gridcolor="#E3E8DF",
                    fixedrange=True
                )

            )

            st.plotly_chart(

                figure,

                use_container_width=True,

                config={"displayModeBar": False}

            )

    st.caption(
        "Illustrative operational CO₂ estimates. "
        "Actual emissions depend on vehicle efficiency, "
        "occupancy and electricity sources. "
        "These estimates do not quantify changes in local AQI."
    )

    impact_signature = str({

        "original": original,

        "alternative": alternative,

        "distance": travel_distance,

        "days": travel_days,

        "participants": participants

    })

    if st.session_state.get("impact_signature") != impact_signature:

        st.session_state.impact_signature = impact_signature

        st.session_state.impact_explanation = ""

    if st.button(

        "Explain my environmental impact  ✦",

        type="primary"

    ):

        result_text = run_ai(

            generate_response,

            """
            Explain the calculated environmental impact.

            Use the exact supplied calculation results.
            Explain whether emissions increase or decrease.
            Discuss the practical benefits and limitations.
            Distinguish climate impact from local pollution
            and personal pollution exposure.
            Respond in the selected language.
            """,

            {
                **context,

                "original_transport": original,

                "alternative_transport": alternative,

                "calculated_impact": result

            }

        )

        if result_text:

            st.session_state.impact_explanation = result_text

    ai_output(
        st.session_state.impact_explanation
    )


# =====================================================
# PAGE 06 — COMMUNITY
# =====================================================

elif page == "Community":

    section(
        "06 / Collective responsibility",
        "Clean air is a collective effort.",
        "Build coordinated sustainability plans "
        "for your neighbourhood, institution or workplace."
    )

    left, right = st.columns(
        [1, 1.3],
        gap="medium"
    )

    with left:

        with st.container(border=True):

            render(f'''
            <div class="feature-icon">
                {icon("users")}
            </div>

            <div class="section-title"
                style="font-size:25px">
                Build a community initiative.
            </div>
            ''')

            community_type = st.selectbox(

                "Community type",

                [
                    "Residential society",
                    "School",
                    "College",
                    "Office",
                    "Neighbourhood"
                ]

            )

            members = st.number_input(

                "Estimated participants",

                min_value=2,

                max_value=100000,

                value=50

            )

            objective = st.selectbox(

                "Primary objective",

                [
                    "Reduce transportation emissions",
                    "Improve indoor air quality",
                    "Prevent waste burning",
                    "Increase public awareness",
                    "All objectives"
                ]

            )

            community_budget = st.selectbox(

                "Community initiative budget",

                [
                    "Zero-cost initiative",
                    "Below ₹5,000",
                    "₹5,000–₹20,000",
                    "Above ₹20,000"
                ]

            )

            if st.button(

                "Generate community action plan  ✦",

                type="primary",

                use_container_width=True

            ):

                st.session_state.community_plan = ""

                result = run_ai(

                    generate_community_plan,

                    {

                        **context,

                        "community_type": community_type,

                        "participants": members,

                        "objective": objective,

                        "community_budget": community_budget

                    }

                )

                if result:

                    st.session_state.community_plan = result

    with right:

        if st.session_state.community_plan:

            ai_output(
                st.session_state.community_plan
            )

            st.download_button(

                "Download community action plan",

                st.session_state.community_plan,

                file_name="breathe-community-plan.md",

                use_container_width=True

            )

        else:

            with st.container(border=True):

                render('''
                <div class="section-title">
                    Together, we can do more.
                </div>

                <div class="section-description">
                    Create a seven-day initiative with
                    achievable goals, shared responsibilities
                    and measurable participation.
                </div>
                ''')

                st.metric(
                    "Potential community participants",
                    f"{members:,}"
                )

                st.markdown("""
                **Your plan will include**

                - Daily community action items.
                - Individual and shared responsibilities.
                - Low-emission mobility initiatives.
                - Awareness and education activities.
                - Budget-sensitive recommendations.
                - Measurable participation targets.
                """)


# =====================================================
# APPLICATION FOOTER
# =====================================================

render('''
<div class="app-footer">

    <div>

        <div class="footer-brand">
            breathe.
        </div>

        <div style="margin-top:5px">
            Environmental intelligence for everyday life.
        </div>

    </div>

    <div style="text-align:right">

        DESIGNED FOR A CLEANER TOMORROW<br>

        <span style="font-size:10px">
            GENAI · ENVIRONMENT · COMMUNITY
        </span>

    </div>

</div>
''')


st.caption(
    "Educational environmental guidance only. "
    "AI-generated recommendations may contain errors. "
    "Follow official local advisories and seek "
    "medical care for concerning symptoms."
)


st.markdown(
    "[Open-Meteo](https://open-meteo.com/) · "
    "[Copernicus CAMS](https://atmosphere.copernicus.eu/) · "
    "[Central Pollution Control Board](https://cpcb.nic.in/)"
)