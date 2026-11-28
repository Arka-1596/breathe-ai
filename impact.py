# Illustrative CO2 emission assumptions.
# These are not certified local emission factors.

EMISSION_FACTORS = {
    "Petrol Car": 0.18,
    "Diesel Car": 0.17,
    "Motorcycle": 0.08,
    "Bus": 0.06,
    "Metro": 0.04,
    "Bicycle": 0.0,
    "Walking": 0.0
}


def calculate_impact(
    current_transport,
    alternative_transport,
    distance,
    travel_days,
    participants=1
):

    total_distance = (
        distance * travel_days * participants
    )

    current_emissions = (
        total_distance *
        EMISSION_FACTORS[current_transport]
    )

    alternative_emissions = (
        total_distance *
        EMISSION_FACTORS[alternative_transport]
    )

    savings = (
        current_emissions -
        alternative_emissions
    )

    percentage = (
        savings / current_emissions * 100
        if current_emissions > 0 else None
    )

    return {
        "distance": total_distance,
        "current_emissions": round(
            current_emissions, 2
        ),
        "alternative_emissions": round(
            alternative_emissions, 2
        ),
        "monthly_savings": round(savings, 2),
        "annual_savings": round(
            savings * 12, 2
        ),
        "percentage": (
            round(percentage, 1)
            if percentage is not None else None
        )
    }