def generate_explanation(n, p, k, ph, fertilizer):

    explanation = f"""
    Soil Analysis Report:
    Nitrogen (N): {n}
    Phosphorus (P): {p}
    Potassium (K): {k}
    pH Level: {ph}

    Recommended Fertilizer: {fertilizer}

    Advice:
    Apply the recommended fertilizer in balanced quantity.
    Maintain proper irrigation.
    Monitor soil nutrients every season for better yield.
    """

    return explanation