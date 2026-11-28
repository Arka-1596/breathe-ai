# Breathe

### Know your air. Change your impact.

Breathe is a location-aware, Generative AI-powered environmental
assistant designed to help families and communities navigate severe
winter smog and urban air pollution.

The application transforms environmental data into personalized,
actionable recommendations, helping individuals reduce pollution
exposure, adopt sustainable lifestyles and understand the impact
of their everyday decisions.

---

## Problem Statement

Urban air pollution and winter smog pose significant challenges
to public health and environmental sustainability.

While conventional air-quality platforms provide pollution
statistics, they often fail to explain what individuals and
communities should do in response.

Breathe bridges this gap by combining location-specific
environmental intelligence with Generative AI to provide
practical, personalized and explainable recommendations.

## Features

### 1. Location-Based Environmental Intelligence

- City-based location search.
- Current modeled US Air Quality Index.
- PM2.5 and PM10 concentrations.
- Interactive 24-hour pollution forecasts.
- Dynamic pollution severity classification.
- Identification of relatively lower pollution periods.

### 2. Personalized Daily Routine Generator

Generates clean-air routines based on:

- Location and local air quality.
- Household size and age groups.
- Daily lifestyle.
- Transportation preferences.
- Travel distance.
- Activity schedules.
- Available budget.

### 3. Ask Breathe

A context-aware conversational AI assistant that provides
personalized recommendations about air pollution, sustainable
living and practical exposure-reduction measures.

### 4. Indoor Air Quality Advisor

Generates household-specific recommendations for:

- Ventilation management.
- Indoor pollution source reduction.
- Cleaning and dust management.
- Appropriate air filtration.
- Affordable indoor air-quality improvements.

### 5. Environmental Impact Calculator

Estimates the operational carbon dioxide emissions associated
with different transportation choices.

Provides:

- Monthly emission comparisons.
- Annual emission comparisons.
- Percentage change in estimated emissions.
- Interactive visualizations.
- AI-generated explanations of environmental impact.

### 6. Community Action Planner

Generates seven-day sustainability action plans for:

- Residential societies.
- Schools and colleges.
- Offices.
- Neighbourhoods.

Recommendations consider community size, objectives and budget.

### 7. Multilingual AI Assistance

Supports AI-generated recommendations in:

- English
- Hindi
- Bengali

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic and backend |
| Streamlit | Interactive web application |
| Google Gemini | Generative AI |
| Google GenAI SDK | Gemini API integration |
| Open-Meteo | Environmental and location data |
| Copernicus CAMS | Atmospheric modeling data |
| Pandas | Data processing |
| Plotly | Interactive data visualization |
| HTML and CSS | Custom frontend design |
| CSS animations | Motion design and micro-interactions |

## System Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Interface]
    B --> C[Location and Lifestyle Profile]
    C --> D[Open-Meteo Geocoding API]
    D --> E[Air Quality API]
    E --> F[Environmental Data Processing]
    F --> G[AQI Dashboard and Forecast]
    F --> H[Context Construction]
    C --> H
    H --> I[Google Gemini API]
    I --> J[Personalized Daily Routine]
    I --> K[Conversational Assistant]
    I --> L[Indoor Air Recommendations]
    I --> M[Community Action Plan]
    C --> N[Deterministic Impact Calculator]
    N --> O[Emission Comparison]
    O --> I
```

## Generative AI Implementation

Breathe uses Google Gemini through the Google GenAI Python SDK.

The AI engine receives structured environmental and lifestyle
context to generate personalized recommendations.

Generative AI is utilized for:

1. Personalized daily routine generation.
2. Context-aware conversational assistance.
3. Indoor air-quality improvement plans.
4. Community sustainability strategies.
5. Environmental impact explanations.
6. Multilingual recommendation generation.

The application separates deterministic calculations from
generative AI responses to reduce the risk of fabricated
environmental statistics.

## Project Structure

```text
breathe-ai/
├── app.py
├── styles.py
├── animations.py
├── air_quality.py
├── ai_engine.py
├── impact.py
├── test_ai.py
├── requirements.txt
├── README.md
├── .gitignore
└── .streamlit/
    └── config.toml
```

## Local Installation

Clone the repository:

```bash
git clone https://github.com/Arka-1596/breathe-ai.git
cd breathe-ai
```

Create a Python virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a local `.streamlit/secrets.toml` file:

```toml
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
GEMINI_MODEL = "gemini-3.8-flash"
```

Obtain a Gemini API key from:

https://aistudio.google.com/apikey

Verify the AI connection:

```bash
python test_ai.py
```

Run the application:

```bash
python -m streamlit run app.py
```

Open:

http://localhost:8501

## Environmental Data Sources

- Open-Meteo Air Quality API:
  https://open-meteo.com/en/docs/air-quality-api

- Open-Meteo Geocoding API:
  https://open-meteo.com/en/docs/geocoding-api

- Copernicus Atmosphere Monitoring Service:
  https://atmosphere.copernicus.eu/

## Responsible AI and Data Limitations

Breathe provides educational environmental guidance and is not
a medical diagnosis or emergency response platform.

Air-quality values are atmospheric model estimates rather
than direct local monitoring station measurements.

The application displays US AQI, which differs from India's
CPCB AQI classification.

Carbon emission calculations use illustrative emission
factors. Actual emissions depend on transportation efficiency,
occupancy and energy sources.

Estimated carbon dioxide savings do not directly quantify
changes in local air quality.

AI-generated recommendations may contain errors and should
be considered alongside official local advisories.

## Future Scope

- CPCB monitoring station integration.
- Hyperlocal IoT air-quality monitoring.
- Personalized pollution alerts.
- Community sustainability dashboards.
- Long-term environmental impact tracking.
- Progressive Web App and mobile application.
- Expanded regional language support.

## Developer

Arka Chowdhury

B.Tech Electrical Engineering  
Institute of Engineering and Management, Kolkata

GitHub: https://github.com/Arka-1596

---

**Breathe — Know your air. Change your impact.**