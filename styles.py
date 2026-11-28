import streamlit as st


def load_styles():

    st.html("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=IBM+Plex+Mono:wght@400;500;600&display=swap');


/* ==================================================
   01. DESIGN TOKENS
   ================================================== */

:root {

    --canvas: #F4F5F0;
    --surface: #FFFFFF;
    --surface-muted: #EDF0E9;

    --ink: #17201C;
    --secondary: #46544C;
    --muted: #59665E;

    --green: #245B43;
    --green-dark: #173F2D;
    --green-light: #E1EDDE;

    --lime: #DCEB9A;

    --border: #D5DBD3;

    --warning: #81551B;
    --danger: #973A32;

    --sans: 'Manrope', Arial, sans-serif;
    --mono: 'IBM Plex Mono', Consolas, monospace;

}


/* ==================================================
   02. GLOBAL TYPOGRAPHY
   ================================================== */

html,
body,
.stApp {

    background: var(--canvas) !important;
    color: var(--ink) !important;
    font-family: var(--sans) !important;

}

.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4 {

    font-family: var(--sans) !important;
    font-weight: 700 !important;
    font-style: normal !important;
    letter-spacing: -0.045em !important;
    color: var(--ink) !important;

}

.stApp p,
.stApp label,
.stApp button,
.stApp input,
.stApp textarea {

    font-family: var(--sans) !important;

}

.stApp p {

    line-height: 1.7;

}

.stApp input,
.stApp textarea {

    color: var(--ink) !important;
    caret-color: var(--green) !important;

}

.stApp input::placeholder,
.stApp textarea::placeholder {

    color: #69756D !important;
    opacity: 1 !important;

}

.stApp a {

    color: var(--green);

}

.stApp em {

    font-style: normal;

}


/* ==================================================
   03. APPLICATION LAYOUT
   ================================================== */

.block-container {

    max-width: 1600px;
    padding: 2rem 2.5rem 3rem !important;

}

[data-testid="stHeader"] {

    background: var(--canvas) !important;

}

[data-testid="stMainBlockContainer"] {

    background: var(--canvas);

}

[data-testid="stVerticalBlock"] {

    gap: 1rem;

}

#MainMenu {

    visibility: hidden;

}

footer {

    visibility: hidden;

}

hr {

    border-color: var(--border) !important;

}


/* ==================================================
   04. SIDEBAR
   ================================================== */

[data-testid="stSidebar"] {

    background: var(--surface) !important;
    border-right: 1px solid var(--border);

}

[data-testid="stSidebar"] > div:first-child {

    background: var(--surface) !important;

}

[data-testid="stSidebarContent"] {

    background: var(--surface) !important;

}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p {

    color: var(--ink) !important;

}

[data-testid="stSidebar"] hr {

    margin: 0.8rem 0 !important;
    border-color: var(--border) !important;

}

[data-testid="stSidebar"] label p {

    font-size: 12px !important;
    font-weight: 700 !important;

}

[data-testid="stSidebar"] [data-testid="stVerticalBlock"] {

    gap: 0.8rem;

}

[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {

    color: var(--muted) !important;
    font-size: 11px !important;
    line-height: 1.6 !important;

}


/* ==================================================
   05. BRAND IDENTITY
   ================================================== */

.brand {

    display: flex;
    align-items: center;
    gap: 12px;

    padding: 8px 0 20px;
    margin-bottom: 12px;

    border-bottom: 1px solid var(--border);

}

.brand-symbol {

    display: grid;
    place-items: center;

    width: 44px;
    height: 44px;

    flex-shrink: 0;

    border-radius: 10px;

    background: var(--green);
    color: #FFFFFF;

    font-family: var(--sans);
    font-size: 23px;
    font-weight: 800;

}

/* Replaces icons removed by HTML sanitization. */

.brand-symbol svg {

    display: none;

}

.brand-symbol::after {

    content: "V";

}

.brand-name {

    font-family: var(--sans);
    font-size: 21px;
    font-weight: 800;
    letter-spacing: -1.2px;

    color: var(--ink);

}

.brand-caption {

    color: var(--muted);
    font-size: 10px;
    font-weight: 600;
    margin-top: 3px;

}

.sidebar-section {

    font-family: var(--mono);
    font-size: 10px;
    font-weight: 500;
    letter-spacing: 1px;

    color: var(--green);

    text-transform: uppercase;

    margin: 8px 0 4px;

}


/* ==================================================
   06. FORM CONTROLS
   ================================================== */

[data-baseweb="input"],
[data-baseweb="base-input"],
[data-baseweb="textarea"] {

    background: #FFFFFF !important;

    color: var(--ink) !important;

    border-color: var(--border) !important;

    border-radius: 8px !important;

}

[data-baseweb="input"] input,
[data-baseweb="base-input"] input {

    background: transparent !important;

    color: var(--ink) !important;

    -webkit-text-fill-color: var(--ink) !important;

    font-size: 13px !important;

}

[data-baseweb="select"] > div {

    background: #FFFFFF !important;

    color: var(--ink) !important;

    border-color: var(--border) !important;

    border-radius: 8px !important;

}

[data-baseweb="select"] [role="combobox"] {

    color: var(--ink) !important;

}

[data-baseweb="select"] svg {

    color: var(--secondary) !important;

}

[data-baseweb="select"] > div > div {

    color: var(--ink) !important;

}

[data-baseweb="select"] [data-baseweb="tag"] {

    background: #DFEBDD !important;

    color: #173F2D !important;

    border-radius: 5px !important;

}

[data-baseweb="tag"] span,
[data-baseweb="tag"] svg {

    color: #173F2D !important;

}

[data-baseweb="popover"] [role="listbox"],
[data-baseweb="menu"] {

    background: #FFFFFF !important;

    color: var(--ink) !important;

}

[role="option"] {

    color: var(--ink) !important;

}

[role="option"]:hover,
[role="option"][aria-selected="true"] {

    background: #E4EDE0 !important;

    color: var(--green-dark) !important;

}

[data-testid="stNumberInput"] button {

    background: #EDF0E9 !important;
    color: var(--ink) !important;

}

[data-testid="stNumberInput"] button svg {

    color: var(--ink) !important;

}

[data-testid="stWidgetLabel"] p {

    color: var(--ink) !important;
    font-weight: 600;

}

[data-baseweb="input"]:focus-within,
[data-baseweb="select"]:focus-within {

    outline: 2px solid #89AA91 !important;
    outline-offset: 1px;

}

button:focus-visible,
input:focus-visible,
textarea:focus-visible {

    outline: 2px solid var(--green) !important;
    outline-offset: 3px;

}


/* ==================================================
   07. COMPACT HEADER
   ================================================== */

.hero {

    position: relative;

    background: #173F2D;

    border: 1px solid #173F2D;
    border-radius: 12px;

    min-height: unset !important;

    padding: 28px 32px !important;

    overflow: hidden;

}

.hero::after {

    content: "";

    position: absolute;

    top: -80px;
    right: -30px;

    width: 270px;
    height: 270px;

    border-radius: 50%;

    border: 1px solid rgba(220, 235, 154, 0.25);

    box-shadow:
        0 0 0 28px rgba(220, 235, 154, 0.04),
        0 0 0 56px rgba(220, 235, 154, 0.04),
        0 0 0 84px rgba(220, 235, 154, 0.04);

    pointer-events: none;

}

.hero-content {

    position: relative;
    z-index: 2;
    max-width: 760px;

}

.hero-kicker {

    font-family: var(--mono);
    font-size: 10px;
    letter-spacing: 1.8px;
    font-weight: 500;

    color: #DCEB9A;

    text-transform: uppercase;

    margin-bottom: 14px;

}

.hero-heading {

    font-family: var(--sans);

    font-weight: 700;

    font-style: normal;

    font-size: clamp(27px, 3vw, 43px);

    letter-spacing: -1.8px;

    line-height: 1.18;

    color: #FFFFFF;

    margin-bottom: 12px;

}

.hero-heading em {

    font-family: inherit;
    font-weight: inherit;
    font-style: normal !important;

    color: #FFFFFF;

}

.hero-heading br {

    display: none;

}

.hero-heading em::before {

    content: " ";

}

.hero-description {

    font-family: var(--sans);

    font-size: 13px;

    color: #D5E4D8;

    line-height: 1.7;

    max-width: 620px;

}

.hero-art {

    display: none !important;

}

.hero-index {

    position: absolute;

    right: 24px;
    top: 20px;

    font-family: var(--mono);

    color: #B6D0BC;

    font-size: 9px;

    letter-spacing: 1px;

}


/* ==================================================
   08. LOCATION AND DATA STRIP
   ================================================== */

.location-strip {

    display: flex;
    align-items: center;
    flex-wrap: wrap;

    gap: 10px 18px;

    padding: 4px 0 10px;

    font-size: 12px;

    color: var(--secondary);

}

.location-name {

    color: var(--ink);

    font-size: 13px;
    font-weight: 700;

}

.location-time {

    font-family: var(--mono);
    font-size: 10px;

    color: var(--secondary);

}

.data-label {

    font-family: var(--mono);

    font-size: 9px;
    font-weight: 500;

    padding: 6px 10px;

    color: var(--green-dark);

    background: #E5EDE1;

    border: 1px solid #CBDAC8;

    border-radius: 4px;

    text-transform: uppercase;

}


/* ==================================================
   09. MAIN NAVIGATION
   ================================================== */

[data-testid="stMain"] [data-testid="stRadio"]
div[role="radiogroup"] {

    display: flex;

    gap: 5px;

    flex-wrap: wrap;

    background: #FFFFFF !important;

    border: 1px solid var(--border);

    padding: 6px;

    border-radius: 9px;

    width: 100%;

}

[data-testid="stMain"] [data-testid="stRadio"]
div[role="radiogroup"] label {

    min-height: 42px;

    flex: 1 1 auto;

    display: flex;

    align-items: center;
    justify-content: center;

    gap: 6px;

    padding: 10px 14px;

    border-radius: 6px;

    cursor: pointer;

    background: #FFFFFF !important;

    color: #26382E !important;

}

[data-testid="stMain"] [data-testid="stRadio"]
div[role="radiogroup"] label p {

    color: #26382E !important;

    font-size: 12px !important;

    font-weight: 700 !important;

    white-space: nowrap;

}

[data-testid="stMain"] [data-testid="stRadio"]
div[role="radiogroup"] label:has(input:checked) {

    background: #245B43 !important;

    color: #FFFFFF !important;

}

[data-testid="stMain"] [data-testid="stRadio"]
div[role="radiogroup"] label:has(input:checked) p {

    color: #FFFFFF !important;

}

[data-testid="stMain"] [data-testid="stRadio"]
div[role="radiogroup"] label:hover:not(:has(input:checked)) {

    background: #EDF2E9 !important;

}

/* Hide only the native radio indicator, not its label. */

[data-testid="stMain"] [data-testid="stRadio"]
div[role="radiogroup"] label > div:first-of-type:not(:last-of-type) {

    display: none !important;

}


/* ==================================================
   10. SECTION HIERARCHY
   ================================================== */

.section-kicker {

    font-family: var(--mono);

    font-size: 10px;

    font-weight: 500;

    text-transform: uppercase;

    letter-spacing: 1.5px;

    color: var(--green);

    margin: 15px 0 7px;

}

.section-title {

    font-family: var(--sans);

    font-size: 27px;

    font-weight: 700;

    color: var(--ink);

    letter-spacing: -1.1px;

    line-height: 1.3;

    margin: 4px 0 9px;

}

.section-description {

    font-family: var(--sans);

    font-size: 13px;

    line-height: 1.7;

    color: var(--secondary);

    max-width: 800px;

    margin-bottom: 14px;

}

.card-label {

    font-family: var(--mono);

    font-size: 10px;

    letter-spacing: 1px;

    text-transform: uppercase;

    color: var(--secondary);

    font-weight: 500;

}


/* ==================================================
   11. AQI INFORMATION CARD
   ================================================== */

.aqi-card {

    position: relative;

    overflow: hidden;

    min-height: 210px;

    padding: 22px;

    border-radius: 10px;

    color: #FFFFFF;

}

/* Status backgrounds are supplied by app.py.
   A dark overlay improves white-text contrast. */

.aqi-card::before {

    content: "";

    position: absolute;

    inset: 0;

    background: rgba(0, 0, 0, 0.13);

    pointer-events: none;

}

.aqi-card > * {

    position: relative;

    z-index: 1;

}

.aqi-label {

    font-family: var(--mono);

    font-size: 10px;

    font-weight: 500;

    letter-spacing: 1.3px;

    text-transform: uppercase;

    color: #FFFFFF;

}

.aqi-reading {

    display: flex;

    align-items: center;

    flex-wrap: wrap;

    gap: 14px;

    margin: 15px 0;

}

.aqi-number {

    font-family: var(--sans);

    font-size: clamp(52px, 5vw, 76px);

    font-weight: 700;

    font-variant-numeric: tabular-nums;

    letter-spacing: -4px;

    line-height: 1;

    color: #FFFFFF;

}

.aqi-status {

    font-family: var(--sans);

    background: rgba(0, 0, 0, 0.24);

    border: 1px solid rgba(255,255,255,0.3);

    color: #FFFFFF;

    padding: 7px 11px;

    font-size: 11px;

    font-weight: 700;

    border-radius: 5px;

}

.aqi-description {

    color: #FFFFFF;

    font-size: 12px;

    line-height: 1.6;

    max-width: 350px;

}

.aqi-scale {

    display: flex;

    gap: 4px;

    margin-top: 18px;

}

.aqi-segment {

    height: 5px;

    flex: 1;

    border-radius: 2px;

}

.scale-caption {

    display: flex;

    justify-content: space-between;

    font-family: var(--mono);

    color: #FFFFFF;

    font-size: 9px;

    margin-top: 8px;

}


/* ==================================================
   12. POLLUTANT DATA CARDS
   ================================================== */

.pollutant-card {

    background: #FFFFFF;

    border: 1px solid var(--border);

    border-radius: 9px;

    min-height: 114px;

    padding: 17px;

}

.pollutant-name {

    font-family: var(--mono);

    font-size: 11px;

    font-weight: 600;

    letter-spacing: 0.5px;

    color: var(--secondary);

}

.pollutant-value {

    font-family: var(--sans);

    color: var(--ink);

    font-size: 33px;

    font-weight: 700;

    letter-spacing: -1.6px;

    font-variant-numeric: tabular-nums;

    line-height: 1.25;

    margin: 9px 0 4px;

}

.pollutant-unit {

    font-family: var(--sans);

    font-size: 10px;

    color: var(--muted);

}


/* ==================================================
   13. CONTAINERS AND VISUALIZATIONS
   ================================================== */

[data-testid="stVerticalBlockBorderWrapper"],
[data-testid="stVerticalBlock"][style*="border"] {

    background: #FFFFFF !important;

    border: 1px solid var(--border) !important;

    border-radius: 10px !important;

    box-shadow: none !important;

}

[data-testid="stPlotlyChart"] {

    background: transparent !important;

}

[data-testid="stCaptionContainer"] p {

    color: var(--muted) !important;

    font-size: 11px !important;

    line-height: 1.65;

}


/* ==================================================
   14. ADVISORY CARDS
   ================================================== */

.advisory {

    background: #E5EEE2;

    border: 1px solid #C9D9C5;

    border-left: 4px solid #47774E;

    border-radius: 7px;

    min-height: 120px;

    padding: 17px 20px;

}

.advisory.warning {

    background: #FAF0D9;

    border-color: #E6D6AD;

    border-left-color: #A47027;

}

.advisory.danger {

    background: #F8E6E2;

    border-color: #E5C6BF;

    border-left-color: #AD4D3E;

}

.advisory-kicker {

    font-family: var(--mono);

    font-size: 9px;

    font-weight: 600;

    letter-spacing: 1px;

    color: #3D6043;

    margin-bottom: 9px;

}

.advisory-title {

    font-family: var(--sans);

    font-size: 14px;

    font-weight: 800;

    color: #214A31;

    margin-bottom: 7px;

}

.advisory-body {

    font-size: 12px;

    line-height: 1.7;

    color: #344C3B;

}

.advisory.warning .advisory-kicker,
.advisory.warning .advisory-title,
.advisory.warning .advisory-body {

    color: #68471D;

}

.advisory.danger .advisory-kicker,
.advisory.danger .advisory-title,
.advisory.danger .advisory-body {

    color: #78332D;

}


/* ==================================================
   15. FEATURE CARDS
   ================================================== */

.feature-number {

    font-family: var(--mono);

    font-size: 10px;

    letter-spacing: 1px;

    color: var(--muted);

    margin: 3px 0 12px;

}

.feature-icon {

    display: none !important;

}

.feature-title {

    font-family: var(--sans);

    font-size: 18px;

    font-weight: 700;

    color: var(--ink);

    letter-spacing: -0.5px;

    margin-bottom: 8px;

}

.feature-description {

    font-family: var(--sans);

    color: var(--secondary);

    font-size: 12px;

    line-height: 1.7;

    min-height: 64px;

}


/* ==================================================
   16. BUTTON SYSTEM
   ================================================== */

.stButton > button,
.stDownloadButton > button {

    min-height: 44px;

    font-family: var(--sans) !important;

    font-size: 12px !important;

    font-weight: 700 !important;

    border-radius: 7px !important;

    border: 1px solid #C8D2C6 !important;

    background: #FFFFFF !important;

    color: #245B43 !important;

    box-shadow: none !important;

    transition:
        background 0.15s ease,
        border-color 0.15s ease;

}

.stButton > button p,
.stDownloadButton > button p {

    color: inherit !important;

    font-weight: inherit !important;

    font-size: inherit !important;

}

.stButton > button:hover,
.stDownloadButton > button:hover {

    background: #EAF0E6 !important;

    color: #173F2D !important;

    border-color: #245B43 !important;

}

button[kind="primary"],
[data-testid="stBaseButton-primary"] {

    background: #245B43 !important;

    color: #FFFFFF !important;

    border-color: #245B43 !important;

}

button[kind="primary"] p,
[data-testid="stBaseButton-primary"] p {

    color: #FFFFFF !important;

}

button[kind="primary"]:hover,
[data-testid="stBaseButton-primary"]:hover {

    background: #173F2D !important;

    color: #FFFFFF !important;

}

.stButton > button:disabled {

    background: #E6EAE4 !important;

    color: #6F786D !important;

}


/* ==================================================
   17. AI OUTPUT AND CHAT
   ================================================== */

.ai-label {

    display: inline-block;

    background: #E4EDD9;

    color: #245B43;

    border: 1px solid #CCDAC0;

    border-radius: 5px;

    font-family: var(--mono);

    font-size: 9px;

    font-weight: 500;

    letter-spacing: 1px;

    padding: 7px 11px;

    margin-bottom: 12px;

}

[data-testid="stChatMessage"] {

    background: #FFFFFF !important;

    color: var(--ink) !important;

    border: 1px solid var(--border);

    border-radius: 10px;

    padding: 17px;

}

[data-testid="stChatMessage"] p {

    color: var(--ink) !important;

    font-size: 13px;

    line-height: 1.75;

}

[data-testid="stChatMessage"] li {

    color: var(--ink) !important;

    line-height: 1.75;

}

[data-testid="stChatInput"] {

    background: #FFFFFF !important;

    border: 1px solid var(--border);

    border-radius: 10px;

}

[data-testid="stChatInput"] textarea {

    background: #FFFFFF !important;

    color: var(--ink) !important;

    -webkit-text-fill-color: var(--ink) !important;

    font-size: 13px;

}

[data-testid="stChatInput"] button svg {

    color: var(--green) !important;

}

[data-testid="stMarkdownContainer"] table {

    background: #FFFFFF;

    color: var(--ink);

}

[data-testid="stMarkdownContainer"] th {

    background: #E6EDE1;

    color: var(--ink);

}


/* ==================================================
   18. NUMERICAL METRICS
   ================================================== */

[data-testid="stMetric"] {

    background: #FFFFFF;

    color: var(--ink);

    border: 1px solid var(--border);

    border-radius: 9px;

    padding: 19px;

}

[data-testid="stMetricLabel"] p {

    font-family: var(--sans) !important;

    color: var(--secondary) !important;

    font-size: 12px !important;

    font-weight: 600 !important;

}

[data-testid="stMetricValue"] {

    font-family: var(--sans);

    font-weight: 700;

    font-variant-numeric: tabular-nums;

    color: var(--ink) !important;

    letter-spacing: -1.3px;

}


/* ==================================================
   19. FOOTER
   ================================================== */

.app-footer {

    display: flex;

    justify-content: space-between;

    flex-wrap: wrap;

    gap: 18px;

    border-top: 1px solid var(--border);

    padding-top: 22px;

    margin-top: 30px;

    color: var(--secondary);

    font-size: 10px;

    line-height: 1.7;

}

.footer-brand {

    font-family: var(--sans);

    font-size: 19px;

    font-weight: 800;

    letter-spacing: -1px;

    color: var(--ink);

}


/* ==================================================
   20. RESPONSIVE DESIGN
   ================================================== */

@media screen and (max-width: 1100px) {

    .block-container {

        padding: 1.5rem !important;

    }

    .hero-index {

        display: none;

    }

    .hero {

        padding: 25px !important;

    }

    .aqi-number {

        font-size: 62px;

    }

    .pollutant-value {

        font-size: 27px;

    }

}

@media screen and (max-width: 640px) {

    .block-container {

        padding: 1rem !important;

    }

    .hero {

        padding: 22px !important;

    }

    .hero-heading {

        font-size: 30px;

        letter-spacing: -1.2px;

    }

    .hero-description {

        font-size: 12px;

    }

    .hero::after {

        opacity: 0.3;

    }

    .section-title {

        font-size: 23px;

    }

    .feature-description {

        min-height: unset;

    }

    [data-testid="stMain"] [data-testid="stRadio"]
    div[role="radiogroup"] label {

        flex: 1 1 30%;

        padding: 9px;

    }

}

@media (prefers-reduced-motion: reduce) {

    *,
    *::before,
    *::after {

        animation: none !important;

        transition: none !important;

    }

}

</style>
""")