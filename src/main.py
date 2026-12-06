"""FastAPI app for Flight Management AI (SQLite-free in-memory demo store)."""
import copy, os, uuid
from fastapi import FastAPI
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel, Field
from src.data import FLIGHTS
from src.risk import delay_risk

app = FastAPI(title="Flight Management AI", version="1.0.0",
              description="Search flights, book seats, predict delay risk — local heuristic.")
flights = copy.deepcopy(FLIGHTS)
BOOKINGS: dict[str, dict] = {}

class BookingIn(BaseModel):
    flight_id: str
    passenger: str = Field(..., min_length=2)
    seats: int = Field(1, ge=1, le=6)

class RiskIn(BaseModel):
    weather: int = Field(..., ge=0, le=10)
    congestion: int = Field(..., ge=0, le=10)
    hour: int = Field(..., ge=0, le=23)
    load_factor: float = Field(..., ge=0, le=1)

@app.get("/health")
def health():
    return {"status": "ok", "service": "flight-management-ai", "mode": "local-heuristic"}

@app.get("/flights")
def list_flights(origin: str | None = None, destination: str | None = None):
    out = flights
    if origin: out = [f for f in out if f["origin"] == origin.upper()]
    if destination: out = [f for f in out if f["destination"] == destination.upper()]
    return out

@app.get("/flights/{flight_id}")
def get_flight(flight_id: str):
    for f in flights:
        if f["id"] == flight_id.upper(): return f
    return JSONResponse({"error": "flight not found"}, status_code=404)

@app.post("/book")
def book(inp: BookingIn):
    for f in flights:
        if f["id"] == inp.flight_id.upper():
            if f["seats_left"] < inp.seats: return JSONResponse({"error": "not enough seats"}, status_code=409)
            f["seats_left"] -= inp.seats
            bid = str(uuid.uuid4())[:8].upper()
            BOOKINGS[bid] = {"booking_id": bid, "flight_id": f["id"], "passenger": inp.passenger,
                             "seats": inp.seats, "total_bdt": inp.seats * f["price_bdt"], "status": "confirmed"}
            return BOOKINGS[bid]
    return JSONResponse({"error": "flight not found"}, status_code=404)

@app.get("/bookings/{booking_id}")
def get_booking(booking_id: str):
    return BOOKINGS.get(booking_id.upper()) or JSONResponse({"error": "not found"}, status_code=404)

@app.post("/delay-risk")
def risk(inp: RiskIn):
    return delay_risk(inp.weather, inp.congestion, inp.hour, inp.load_factor)

@app.get("/")
def root():
    return {"message": "Flight Management AI — see /docs"}

@app.get("/ui")
def ui():
    return FileResponse(os.path.join(os.path.dirname(__file__), "..", "static", "index.html"))
