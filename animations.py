import streamlit as st


def load_animations():

    st.html("""
<style>

/* =====================================================
   BREATHE — MOTION DESIGN SYSTEM
   ===================================================== */

:root {
    --motion-fast: 160ms;
    --motion-normal: 300ms;
    --motion-slow: 600ms;
    --motion-ease: cubic-bezier(0.22, 1, 0.36, 1);
}


/* =====================================================
   01. KEYFRAME ANIMATIONS
   ===================================================== */

@keyframes breatheEnter {

    from {
        opacity: 0;
        transform: translateY(12px);
    }

    to {
        opacity: 1;
        transform: translateY(0);
    }

}

@keyframes breatheRings {

    0%, 100% {
        transform: scale(0.95);
        opacity: 0.6;
    }

    50% {
        transform: scale(1.12);
        opacity: 1;
    }

}

@keyframes atmosphereFloat {

    0%, 100% {
        background-position: 0px 0px;
    }

    50% {
        background-position: 20px -30px;
    }

}

@keyframes statusPulse {

    0%, 100% {
        box-shadow: 0 0 0 0 rgba(255,255,255,0.20);
    }

    50% {
        box-shadow: 0 0 0 5px rgba(255,255,255,0.04);
    }

}

@keyframes chartReveal {

    from {
        opacity: 0;
        transform: translateY(5px);
    }

    to {
        opacity: 1;
        transform: translateY(0);
    }

}

@keyframes brandBreathing {

    0%, 100% {
        transform: scale(1);
    }

    50% {
        transform: scale(0.92);
    }

}

@keyframes softShimmer {

    from {
        transform: translateX(-140%) skewX(-18deg);
    }

    to {
        transform: translateX(240%) skewX(-18deg);
    }

}


/* =====================================================
   02. HEADER / ATMOSPHERIC MOTION
   ===================================================== */

.hero {

    isolation: isolate;
    position: relative;
    overflow: hidden;

    animation:
        breatheEnter 600ms var(--motion-ease) both;

}

.hero::after {

    width: 280px;
    height: 280px;

    top: -65px;
    right: -15px;

    border: 1px solid rgba(220,235,154,0.35);

    box-shadow:
        0 0 0 26px rgba(220,235,154,0.045),
        0 0 0 52px rgba(220,235,154,0.035),
        0 0 0 78px rgba(220,235,154,0.025);

    animation:
        breatheRings 8s ease-in-out infinite;

    z-index: 0;

}

.hero::before {

    content: "";

    position: absolute;
    inset: 0;

    background-image:
        radial-gradient(
            circle,
            rgba(220,235,154,0.26) 1px,
            transparent 1.8px
        );

    background-size: 38px 38px;

    mask-image:
        linear-gradient(
            to right,
            transparent 45%,
            black 100%
        );

    -webkit-mask-image:
        linear-gradient(
            to right,
            transparent 45%,
            black 100%
        );

    animation:
        atmosphereFloat 18s ease-in-out infinite;

    pointer-events: none;
    z-index: 0;

}

.hero-content {

    position: relative;
    z-index: 2;

}

.hero-index {

    z-index: 2;

}

.hero-kicker {

    animation:
        breatheEnter 500ms var(--motion-ease) both;

}

.hero-heading {

    animation:
        breatheEnter 650ms var(--motion-ease) 60ms both;

}

.hero-description {

    animation:
        breatheEnter 650ms var(--motion-ease) 140ms both;

}


/* =====================================================
   03. BREATHE LOGO
   ===================================================== */

.brand-symbol {

    position: relative;

    background: #245B43 !important;

    border-radius: 12px !important;

    overflow: hidden;

}

.brand-symbol svg {

    display: none !important;

}

.brand-symbol::before {

    content: "";

    position: absolute;

    width: 27px;
    height: 27px;

    border: 1px solid rgba(255,255,255,0.25);

    border-radius: 50%;

    animation:
        breatheRings 5s ease-in-out infinite;

}

.brand-symbol::after {

    content: "b" !important;

    font-family: 'Manrope', Arial, sans-serif;

    font-size: 28px;

    font-weight: 800;

    line-height: 1;

    color: #FFFFFF;

    animation:
        brandBreathing 5s ease-in-out infinite;

}

.brand-name {

    letter-spacing: -0.8px !important;

    font-weight: 800 !important;

}


/* =====================================================
   04. AQI CARD
   ===================================================== */

.aqi-card {

    animation:
        breatheEnter 550ms var(--motion-ease) both;

    transition:
        box-shadow var(--motion-normal) ease,
        transform var(--motion-normal) ease;

}

.aqi-card:hover {

    transform: translateY(-3px);

    box-shadow:
        0 8px 22px rgba(23,32,28,0.10);

}

.aqi-status {

    display: inline-flex;

    align-items: center;

    gap: 7px;

}

.aqi-status::before {

    content: "";

    width: 7px;
    height: 7px;

    background: #FFFFFF;

    border-radius: 50%;

    flex-shrink: 0;

    animation:
        statusPulse 2.8s ease-in-out infinite;

}

.aqi-number {

    animation:
        breatheEnter 700ms var(--motion-ease) both;

}

.aqi-scale {

    animation:
        chartReveal 850ms var(--motion-ease) both;

}


/* =====================================================
   05. POLLUTANT CARDS
   ===================================================== */

.pollutant-card {

    animation:
        breatheEnter 600ms var(--motion-ease) both;

    transition:
        transform var(--motion-normal) ease,
        border-color var(--motion-normal) ease,
        box-shadow var(--motion-normal) ease;

}

.pollutant-card:hover {

    transform: translateY(-4px);

    border-color: #9BB5A2;

    box-shadow:
        0 8px 20px rgba(36,91,67,0.07);

}


/* =====================================================
   06. FEATURE CARD INTERACTIONS
   ===================================================== */

[data-testid="stVerticalBlockBorderWrapper"]:has(.feature-number),

[data-testid="stVerticalBlock"]:has(> div .feature-number)[style*="border"] {

    transition:
        transform var(--motion-normal) var(--motion-ease),
        box-shadow var(--motion-normal) ease,
        border-color var(--motion-normal) ease;

}

@media (hover: hover) {

    [data-testid="stVerticalBlockBorderWrapper"]:has(.feature-number):hover,

    [data-testid="stVerticalBlock"]:has(> div .feature-number)[style*="border"]:hover {

        transform: translateY(-5px);

        border-color: #A2B8A5 !important;

        box-shadow:
            0 10px 26px rgba(36,91,67,0.08) !important;

    }

}


/* =====================================================
   07. BUTTON MICRO-INTERACTIONS
   ===================================================== */

.stButton > button,
.stDownloadButton > button {

    position: relative;

    overflow: hidden;

    transition:
        transform var(--motion-fast) ease,
        background var(--motion-fast) ease,
        border-color var(--motion-fast) ease,
        box-shadow var(--motion-normal) ease !important;

}

@media (hover: hover) {

    .stButton > button:hover,
    .stDownloadButton > button:hover {

        transform: translateY(-2px);

        box-shadow:
            0 5px 12px rgba(36,91,67,0.09) !important;

    }

}

.stButton > button:active,
.stDownloadButton > button:active {

    transform: scale(0.98);

}

button[kind="primary"]::after,
[data-testid="stBaseButton-primary"]::after {

    content: "";

    position: absolute;

    top: 0;
    left: 0;

    width: 40%;
    height: 100%;

    background:
        linear-gradient(
            90deg,
            transparent,
            rgba(255,255,255,0.13),
            transparent
        );

    transform: translateX(-140%) skewX(-18deg);

    pointer-events: none;

}

button[kind="primary"]:hover::after,
[data-testid="stBaseButton-primary"]:hover::after {

    animation:
        softShimmer 700ms ease-out;

}


/* =====================================================
   08. NAVIGATION
   ===================================================== */

[data-testid="stMain"] [data-testid="stRadio"]
div[role="radiogroup"] label {

    transition:
        background var(--motion-normal) ease,
        color var(--motion-fast) ease,
        transform var(--motion-fast) ease !important;

}

[data-testid="stMain"] [data-testid="stRadio"]
div[role="radiogroup"] label:active {

    transform: scale(0.97);

}

/* Keep radio inputs accessible while hiding
   their redundant visual indicators. */

[data-testid="stMain"] [data-testid="stRadio"]
label[data-baseweb="radio"] > div:first-child {

    width: 0 !important;
    min-width: 0 !important;
    height: 0 !important;

    margin: 0 !important;
    padding: 0 !important;

    overflow: hidden;

    border: none !important;

}


/* =====================================================
   09. CHARTS AND NUMERICAL METRICS
   ===================================================== */

[data-testid="stPlotlyChart"] {

    animation:
        chartReveal 700ms var(--motion-ease) both;

}

[data-testid="stMetric"] {

    animation:
        breatheEnter 500ms var(--motion-ease) both;

    transition:
        border-color var(--motion-normal) ease,
        transform var(--motion-normal) ease;

}

[data-testid="stMetric"]:hover {

    border-color: #A2B8A5 !important;

    transform: translateY(-2px);

}


/* =====================================================
   10. CHAT AND AI OUTPUT
   ===================================================== */

[data-testid="stChatMessage"] {

    animation:
        breatheEnter 350ms var(--motion-ease) both;

}

.ai-label {

    animation:
        breatheEnter 450ms var(--motion-ease) both;

}

[data-testid="stChatInput"] {

    transition:
        box-shadow var(--motion-normal) ease,
        border-color var(--motion-normal) ease;

}

[data-testid="stChatInput"]:focus-within {

    border-color: #245B43 !important;

    box-shadow:
        0 0 0 3px rgba(36,91,67,0.09);

}


/* =====================================================
   11. ADVISORIES
   ===================================================== */

.advisory {

    animation:
        breatheEnter 650ms var(--motion-ease) both;

}


/* =====================================================
   12. FORM CONTROL FEEDBACK
   ===================================================== */

[data-baseweb="input"],
[data-baseweb="select"] > div,
[data-baseweb="textarea"] {

    transition:
        border-color var(--motion-fast) ease,
        box-shadow var(--motion-fast) ease;

}

[data-baseweb="input"]:focus-within,
[data-baseweb="select"]:focus-within {

    box-shadow:
        0 0 0 3px rgba(36,91,67,0.07);

}


/* =====================================================
   13. REMOVE HEADER OVERLAP
   ===================================================== */

[data-testid="stHeader"] {

    background: #F4F5F0 !important;

    box-shadow: none !important;

}

[data-testid="stMainBlockContainer"].block-container {

    padding-top: 4rem !important;

}

.hero-index {

    top: 14px !important;

}


/* =====================================================
   14. MOBILE OPTIMIZATION
   ===================================================== */

@media screen and (max-width: 640px) {

    .hero::after {

        width: 180px;
        height: 180px;

        right: -65px;
        top: -35px;

        opacity: 0.45;

    }

    .hero::before {

        opacity: 0.3;

    }

    .hero-heading {

        font-size: 28px !important;

    }

    [data-testid="stMainBlockContainer"].block-container {

        padding-top: 3.5rem !important;

    }

}


/* =====================================================
   15. ACCESSIBILITY
   Respect operating-system motion preferences.
   ===================================================== */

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