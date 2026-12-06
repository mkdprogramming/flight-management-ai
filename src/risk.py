"""Local-heuristic delay-risk predictor.

Risk 0-100 from transparent features: weather severity, airport
congestion, hour (night fog / peak), load factor, route history.
No ML model file or API key needed.
"""
def delay_risk(weather: int, congestion: int, hour: int, load_factor: float) -> dict:
    w = max(0, min(10, weather)); c = max(0, min(10, congestion))
    peak = 1.0 if hour in (7, 8, 9, 18, 19, 20) else 0.4
    fog = 1.0 if hour in (0, 1, 2, 3, 4, 5) else 0.0  # Dhaka winter fog
    score = round(min(100, w * 5 + c * 3.5 + peak * 8 + fog * 12 + load_factor * 10), 1)
    level = "High" if score >= 60 else "Medium" if score >= 30 else "Low"
    return {"risk_score": score, "risk_level": level,
            "advice": {"High": "Expect delay — rebook or allow 3h buffer.",
                       "Medium": "Possible delay — arrive early.",
                       "Low": "On-time likely."}[level]}
