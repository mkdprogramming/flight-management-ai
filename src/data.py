"""Seed data: Dhaka-centric demo flights (no live airline API)."""
FLIGHTS = [
    {"id": "BG101", "airline": "Biman Bangladesh", "origin": "DAC", "destination": "CGP",
     "departure": "2026-12-06T08:00:00", "price_bdt": 6500, "seats_total": 150, "seats_left": 42},
    {"id": "BS205", "airline": "US-Bangla", "origin": "DAC", "destination": "CXB",
     "departure": "2026-12-06T11:30:00", "price_bdt": 7200, "seats_total": 164, "seats_left": 18},
    {"id": "V312", "airline": "Novoair", "origin": "DAC", "destination": "ZYL",
     "departure": "2026-12-07T07:15:00", "price_bdt": 5800, "seats_total": 68, "seats_left": 5},
    {"id": "BG202", "airline": "Biman Bangladesh", "origin": "DAC", "destination": "DXB",
     "departure": "2026-12-07T19:45:00", "price_bdt": 38500, "seats_total": 250, "seats_left": 97},
    {"id": "SQ447", "airline": "Singapore Airlines", "origin": "DAC", "destination": "SIN",
     "departure": "2026-12-08T10:20:00", "price_bdt": 42000, "seats_total": 220, "seats_left": 61},
]
