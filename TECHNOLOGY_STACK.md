0# RUL Dashboard - Domain & Technology Stack

## Project Domain Stack

**Primary Domain:**
- Predictive Maintenance
- Remaining Useful Life (RUL) Prediction
- Condition-Based Monitoring

**Sub-domains:**
- Artificial Intelligence / Machine Learning
- Deep Learning (Neural Networks)
- Time-Series Data Analysis
- Aerospace Sensor Data Analytics
- Industrial IoT Applications
- Predictive Analytics

**Key Concepts:**
- Degradation Modeling
- Fleet Health Management
- Anomaly Detection
- Real-time Prediction
- Maintenance Scheduling

---

## Frontend Stack

**Framework & Libraries:**
- React.js (UI framework)
- Vite (build tool & dev server)
- JavaScript/JSX (language)

**Styling & UI:**
- CSS3 with custom properties (dark theme, glassmorphism)
- Google Fonts (Inter, Outfit typefaces)
- Custom CSS design system (premium gradients, micro-animations)

**Visualization:**
- Recharts (interactive charts and graphs)
- D3.js (advanced data visualization)
- Lucide React (icon library)
- Custom gauges (RUL displays)
- Health badges (status indicators)

**Additional Tools:**
- HTML5 (markup)
- React Router DOM (client-side routing)
- Vite (build tool & dev server)
- Axios/Fetch (HTTP client)

---

## Backend Stack

**Framework:**
- FastAPI (Python web framework)
- Uvicorn (ASGI server)

**Core Libraries:**
- Python 3.8+ (language)

**Machine Learning & Data Processing:**
- TensorFlow / Keras (deep learning)
- Pandas (data manipulation)
- NumPy (numerical computing)
- Scikit-learn (ML utilities: scalers, KMeans)

**API & Data:**
- REST APIs (architecture)
- JSON (data format)
- PyMongo (MongoDB driver)

**Additional Tools:**
- Python-dotenv (environment config)
- CORS middleware (cross-origin requests)

---

## Database Stack

**Primary Database:**
- MongoDB Atlas (cloud NoSQL)
- Collections:
  - `engines` - Core engine records
  - `watchlist` - Monitored engines
  - `notes` - User annotations
  - `maintenance` - Maintenance schedules
  - `custom_alerts` - Alert rules
  - `alert_ack` - Alert acknowledgments

**Data Storage:**
- JSON-based documents
- Indexed on engine_id, alert_id
- Cloud-hosted (MongoDB Atlas)

**File Storage:**
- Local disk caching (joblib format)
- Model files (.keras format)
- Dataset files (NASA C-MAPSS)

---

## ML Pipeline Stack

**Models:**
- 6-Model Ensemble:
  - 5 snapshot models (trained at different epochs)
  - 1 best model (full convergence)

**Architecture:**
- GRU (Gated Recurrent Units)
- Attention mechanism (temporal weighting)
- Input: 110 engineered features
- Output: RUL (0-125 cycles), Health status, Confidence

**Preprocessing:**
- Operating Condition Clustering (KMeans)
- Per-condition StandardScaler
- Feature Engineering (12 derived features per sensor)
- Global MinMaxScaler

**Dataset:**
- NASA C-MAPSS (Commercial Modular Aero-Propulsion System Simulation)
- 4 datasets (FD001-FD004)
- 707 engines total
- 26 sensor columns per engine
- Time-series sequences (50-cycle windows)

---

## Deployment & Infrastructure

**Server Deployment:**
- FastAPI backend: Port 8000/8001
- React frontend: Port 5173 (dev) / Port 80/443 (production)

**Environment:**
- Local: Windows/Linux/macOS
- Cloud-ready: MongoDB Atlas, containerizable

**Performance:**
- RAM: 4GB minimum
- Inference: Real-time (< 1s per prediction)
- Caching: Joblib disk cache for fast restart

---

## Technology Integration Flow

```
Sensor Data (NASA C-MAPSS)
        ↓
Preprocessing Pipeline (Pandas + Scikit-learn)
        ↓
ML Ensemble Model (TensorFlow/Keras + GRU)
        ↓
FastAPI Backend (REST APIs)
        ↓
MongoDB Atlas (Data Persistence)
        ↓
React Frontend (Dashboard UI)
        ↓
User Interaction (Watchlist, Notes, Alerts, Maintenance)
        ↓
MongoDB (Record Updates)
```

---

## Key Technology Decisions

| Component | Choice | Rationale |
|-----------|--------|-----------|
| Backend | FastAPI | Fast, async, automatic API docs |
| Frontend | React + Vite | Modern, component-based, fast build |
| Database | MongoDB | Flexible schema, good for time-series |
| ML Framework | TensorFlow/Keras | Industry standard, .keras format support |
| Deployment | Cloud-ready | MongoDB Atlas for reliability |
| Caching | Joblib | Fast serialization, low overhead |

---

## Scalability & Performance

**Current Capacity:**
- 707 engines loaded instantly (disk cache)
- 281+ alerts generated
- Real-time predictions (< 1 second)

**Scalability:**
- MongoDB Atlas handles millions of documents
- FastAPI auto-scales with Uvicorn workers
- React frontend lightweight (< 500KB gzipped)
- Model ensemble provides fault tolerance

**Optimization:**
- Chunked preprocessing (memory-efficient)
- Disk caching for fast restarts
- Test-Time Augmentation (TTA) for accuracy
- Per-condition normalization (better generalization)
