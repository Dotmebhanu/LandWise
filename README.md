# 🌍 LandWise — AI-Powered Land Price Intelligence

> **Predict. Compare. Decide.** — An end-to-end AI platform for real estate land valuation in Hyderabad, India.

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Next.js](https://img.shields.io/badge/Next.js-14-000000?style=for-the-badge&logo=nextdotjs&logoColor=white)](https://nextjs.org)
[![XGBoost](https://img.shields.io/badge/XGBoost-ML_Model-FF6600?style=for-the-badge)](https://xgboost.ai)
[![PostGIS](https://img.shields.io/badge/PostGIS-Spatial_DB-336791?style=for-the-badge&logo=postgresql&logoColor=white)](https://postgis.net)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://docker.com)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o--mini-412991?style=for-the-badge&logo=openai&logoColor=white)](https://openai.com)

---

## 🧠 What is LandWise?

**LandWise** is a full-stack AI web application that estimates land prices per square yard in Hyderabad by combining government **circle rates**, **market demand signals**, and **location connectivity scores**. Users simply click on an interactive map to instantly receive an AI-generated price prediction with valuation status (Overvalued / Undervalued / Fair).

The platform also features a conversational **AI chatbot** (powered by GPT-4o-mini) that answers natural language questions about land markets, circle rates, and investment insights.

---

## 🚀 Live Demo

> ⚠️ Self-hosted — clone & run with Docker. See [Quick Start](#-quick-start) below.

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 🗺️ **Interactive Map** | Click anywhere on Hyderabad map → instant price prediction via Geoapify tiles + Leaflet |
| 🤖 **XGBoost ML Model** | Trained on circle rate, demand score & connectivity index to predict market price/sq.yd |
| 💬 **AI Chatbot** | GPT-4o-mini powered assistant for real estate Q&A, embedded as a floating widget |
| ⚖️ **Location Comparator** | Compare two map points side-by-side with full prediction breakdowns |
| 🗄️ **PostGIS Database** | Spatially-aware PostgreSQL for storing circle rates, market listings, and predictions |
| 🐳 **Dockerized** | One-command setup with `docker compose up` |

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    Frontend (Next.js 14)                 │
│   ┌──────────────────┐      ┌───────────────────────┐   │
│   │  Leaflet Map     │      │  ChatbotWidget        │   │
│   │  (Geoapify tiles)│      │  (GPT-4o-mini)        │   │
│   └────────┬─────────┘      └───────────┬───────────┘   │
└────────────┼───────────────────────────┼───────────────┘
             │ REST API calls            │
┌────────────▼───────────────────────────▼───────────────┐
│                   Backend (FastAPI)                      │
│   ┌──────────┐  ┌──────────┐  ┌─────────────────────┐  │
│   │ /predict │  │ /compare │  │ /chat               │  │
│   │ XGBoost  │  │ 2-point  │  │ OpenAI GPT-4o-mini  │  │
│   │ Model    │  │ compare  │  │                     │  │
│   └──────────┘  └──────────┘  └─────────────────────┘  │
│                                                          │
│   ┌──────────────────────────────────────────────────┐  │
│   │           PostGIS (PostgreSQL + Spatial)         │  │
│   │   circle_rate | market_listing | predictions     │  │
│   └──────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────┘
```

---

## 🛠️ Tech Stack

### Backend
- **FastAPI** — High-performance async REST API
- **XGBoost** — Gradient-boosted ML model for price prediction
- **scikit-learn** — Model training utilities & MAPE evaluation
- **PostGIS** — Spatial database for geospatial queries
- **SQLAlchemy + GeoAlchemy2** — ORM with spatial type support
- **OpenAI SDK** — GPT-4o-mini chatbot integration
- **joblib** — Model serialization

### Frontend
- **Next.js 14** (App Router) — React framework
- **Leaflet.js** — Interactive map rendering
- **Geoapify** — Map tile provider
- **Axios** — HTTP client for API calls
- **TypeScript** — Type-safe components

### Infrastructure
- **Docker Compose** — Multi-service orchestration (`db`, `backend`, `frontend`)
- **PostgreSQL 15 + PostGIS 3.4** — Production-grade spatial database

---

## 📁 Project Structure

```
LandWise/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   ├── predict.py       # XGBoost prediction endpoint
│   │   │   ├── compare.py       # Side-by-side location comparator
│   │   │   └── chatbot.py       # GPT-4o-mini AI assistant
│   │   ├── model/
│   │   │   └── model.joblib     # Trained XGBoost model
│   │   └── main.py              # FastAPI app entrypoint with CORS
│   ├── infra/
│   │   ├── schema.sql           # PostGIS schema (circle_rate, predictions, etc.)
│   │   └── train.py             # Model training script (XGBoost + MAPE eval)
│   └── requirements.txt
├── frontend/
│   ├── app/
│   │   ├── components/
│   │   │   ├── GeoapifyMap.tsx  # Leaflet map with click-to-predict
│   │   │   └── ChatbotWidget.tsx# Floating AI chat UI
│   │   └── page.tsx             # Home page
├── docker-compose.yml           # Full stack orchestration
└── .gitignore
```

---

## ⚡ Quick Start

### Prerequisites
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed
- OpenAI API key (optional — for chatbot)
- Geoapify API key (free tier available at [geoapify.com](https://geoapify.com))

### 1. Clone the repo

```bash
git clone https://github.com/Dotmebhanu/LandWise.git
cd LandWise
```

### 2. Set environment variables

Create a `.env` file in the root:

```env
OPENAI_API_KEY=your_openai_key_here
NEXT_PUBLIC_GEOAPIFY_KEY=your_geoapify_key_here
```

### 3. Launch with Docker

```bash
docker compose up --build
```

| Service | URL |
|---|---|
| Frontend | http://localhost:3000 |
| Backend API | http://localhost:8000 |
| API Docs (Swagger) | http://localhost:8000/docs |

### 4. (Optional) Train the ML model

```bash
cd backend
python infra/train.py
```

> Requires `infra/merged_training.csv` with columns: `circle_rate`, `demand_score`, `connectivity_index`, `market_price_per_sqyd`

---

## 🔌 API Reference

### `POST /predict/`
Predict land price for a coordinate.

```json
// Request
{ "lat": 17.4474, "lng": 78.3915 }

// Response
{
  "predicted_price": 72450.00,
  "circle_rate": 65000.00,
  "demand_score": 0.782,
  "connectivity_index": 0.843,
  "market_price": 78250.00,
  "status": "Overvalued"
}
```

### `POST /compare/`
Compare two locations side-by-side.

```json
// Request
{ "points": [{"lat": 17.44, "lng": 78.39}, {"lat": 17.38, "lng": 78.48}] }
```

### `POST /chat/`
Query the AI real estate assistant.

```json
// Request
{ "query": "What are circle rates in Hitech City?" }

// Response
{ "answer": "Circle rates in Hitech City range from ₹80,000–₹1,20,000/sq.yd..." }
```

---

## 🧮 ML Model Details

The XGBoost regression model is trained on three engineered features:

| Feature | Description |
|---|---|
| `circle_rate` | Government-mandated minimum land price (₹/sq.yd) |
| `demand_score` | Normalized demand index (0–1) based on proximity to city center |
| `connectivity_index` | Infrastructure & transport accessibility score (0–1) |

**Training:** `train_test_split(80/20)` → `XGBRegressor(n_estimators=150, max_depth=6, lr=0.05)` with early stopping.

**Evaluation metric:** MAPE (Mean Absolute Percentage Error)

If no trained model is available, a fallback formula is used:
```
predicted_price = circle_rate × (1 + 0.2 × demand + 0.15 × connectivity)
```

---

## 🗄️ Database Schema

```sql
-- Government circle rates with spatial indexing
CREATE TABLE circle_rate (geom GEOGRAPHY(POINT,4326), circle_rate NUMERIC, ...);

-- Real-world market listings
CREATE TABLE market_listing (geom GEOGRAPHY(POINT,4326), listed_price NUMERIC, ...);

-- Cached prediction results
CREATE TABLE predictions (lat, lng, predicted_price, status, computed_at, ...);
```

---

## 🔮 Roadmap

- [ ] Integrate real IGRS (Telangana) circle rate dataset
- [ ] Add heatmap overlay for price density visualization
- [ ] User authentication + saved searches
- [ ] Historical trend charts per locality
- [ ] Mobile-responsive PWA
- [ ] DDoS protection layer (rate limiting, IP filtering)

---

## 🤝 Contributing

1. Fork the repo
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m 'Add your feature'`
4. Push and open a Pull Request

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

---

## 👤 Author

**Bhanu** — [@Dotmebhanu](https://github.com/Dotmebhanu)

> Built with ❤️ in Hyderabad. Combining geospatial intelligence, machine learning, and real-estate domain knowledge to make land investment smarter.

---

<p align="center">
  <strong>⭐ Star this repo if you found it useful!</strong>
</p>
