# ✈️ Flight Management AI

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?logo=fastapi&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?logo=docker&logoColor=white)
![CI](https://img.shields.io/badge/GitHub%20Actions-CI passing-2088FF?logo=githubactions&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

Search flights, book seats and predict **delay risk** — in one small, runnable API. Seed data covers Dhaka (DAC) domestic + international routes (Biman, US-Bangla, Novoair, Singapore Airlines). Delay risk is a transparent local heuristic (weather, congestion, hour, load factor — including Dhaka winter fog), no ML model file or API key needed.

## ✨ Features

- 🔎 Flight search — filter by origin / destination
- 🎫 Booking — seat inventory decrements, booking ID + total in BDT, `GET /bookings/{id}`
- 🧠 AI delay-risk predictor — score 0–100, Low / Medium / High + advice
- 🗄️ Seed data in `src/data.py` (easy to swap for SQLite/Postgres later)
- 🐳 Docker + docker-compose, GitHub Actions CI

## 🏗️ Architecture

```text
Client ──► FastAPI (src/main.py)
              ├─ /flights, /book, /bookings  → in-memory store (seeded from src/data.py)
              └─ /delay-risk                 → src/risk.delay_risk()  weighted heuristic
```

## 🛠️ Tech Stack

| Layer | Tech |
|---|---|
| API | FastAPI, Uvicorn, Pydantic |
| AI (local) | Weighted delay-risk heuristic |
| Storage | In-memory demo store (SQLite-ready via `DATABASE_URL` in `.env.example`) |
| DevOps | Docker, docker-compose, GitHub Actions |
| Tests | pytest + TestClient |

## 🚀 Quickstart

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn src.main:app --reload
# Open http://localhost:8000/docs
```

Docker:

```bash
docker build -t flight-management-ai .
docker run -p 8000:8000 flight-management-ai
# or: docker compose up
```

## 📡 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/health` | Health check |
| `GET` | `/flights?origin=DAC&destination=CGP` | Search flights |
| `GET` | `/flights/{id}` | One flight |
| `POST` | `/book` | `{"flight_id":"BG101","passenger":"...","seats":2}` |
| `GET` | `/bookings/{id}` | Booking status |
| `POST` | `/delay-risk` | `{"weather":0-10,"congestion":0-10,"hour":0-23,"load_factor":0-1}` |
| `GET` | `/docs` | Swagger UI |

Example:

```bash
curl "http://localhost:8000/flights?origin=DAC&destination=CGP"
curl -X POST http://localhost:8000/book -H 'Content-Type: application/json' \
  -d '{"flight_id":"BG101","passenger":"Muktadir Rahman","seats":2}'
curl -X POST http://localhost:8000/delay-risk -H 'Content-Type: application/json' \
  -d '{"weather":9,"congestion":9,"hour":2,"load_factor":0.95}'
# {"risk_score":...,"risk_level":"High","advice":"Expect delay — rebook or allow 3h buffer."}
```

## 🖼️ Screenshots

> _Add a screenshot of `/docs` here — `docs/screenshot.png`_

## 📁 Project Structure

```text
flight-management-ai/
├── src/main.py       # FastAPI app (flights, bookings)
├── src/data.py       # seed flights
├── src/risk.py       # delay-risk heuristic
├── tests/test_flights.py
├── Dockerfile  docker-compose.yml  .env.example
└── .github/workflows/ci.yml
```

## 🗺️ Roadmap

- [ ] SQLite persistence (`DATABASE_URL`)
- [ ] Passenger management + check-in
- [ ] Real weather API for delay risk

## 📄 License

MIT — see [LICENSE](LICENSE).

---

Built by **Md Muktadir Rahman** — AI Software Engineer | DevOps · Dhaka, Bangladesh 🇧🇩

## Demo UI

A static demo page is included at `static/index.html`, served by the app at **GET `/ui`**
(e.g. `http://localhost:8000/ui`). It calls only the endpoints already defined in `src/main.py`
and needs no build step or CDN. Full API docs remain at `/docs`.
