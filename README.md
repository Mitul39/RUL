# RUL (Remaining Useful Life) Dashboard

A predictive maintenance platform using deep learning to forecast engine Remaining Useful Life (RUL) based on NASA C-MAPSS sensor data.

## 🎯 Features

- **ML Ensemble Model**: 6-model ensemble (5 snapshots + best model) for robust RUL predictions
- **Real-time Predictions**: Upload engine sensor data and get immediate health predictions
- **Dashboard Analytics**: Fleet-wide health monitoring with health badges and RUL gauges
- **MongoDB Persistence**: All engine data, notes, maintenance schedules, and alerts stored durably
- **What-If Simulator**: Explore hypothetical maintenance scenarios
- **Alert System**: Custom alerts with acknowledgment tracking
- **Watchlist Management**: Track critical engines

## 🏗️ Architecture

### Backend
- **Framework**: FastAPI (Python)
- **Database**: MongoDB Atlas
- **ML Models**: TensorFlow/Keras (.keras format)
- **Port**: 8001

### Frontend
- **Framework**: React + Vite
- **Port**: 5173

### ML Pipeline
- **Input**: 110 engineered features from 21 sensors (50-cycle sequences)
- **Output**: RUL prediction (0-125 cycles), health status (Healthy/Warning/Critical), confidence metrics
- **Dataset**: NASA C-MAPSS (Commercial Modular Aero-Propulsion System Simulation)

## 📋 Prerequisites

- Python 3.8+
- Node.js 16+
- MongoDB Atlas account
- 4GB RAM minimum

## 🚀 Quick Start

### 1. Clone Repository
```bash
git clone https://github.com/Mitul39/RUL.git
cd RUL
```

### 2. Setup Backend
```bash
# Create virtual environment
python -m venv venv
source venv/Scripts/activate  # On Windows

# Install dependencies
cd backend
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your MongoDB URI and settings

# Start backend
python main.py
```

Backend runs on `http://localhost:8001`

### 3. Setup Frontend
```bash
cd frontend
npm install
npm run dev
```

Frontend runs on `http://localhost:5173`

## 📊 Database Schema

### Collections
- **engines**: Core engine records with predictions
- **watchlist**: Engine IDs marked for monitoring
- **notes**: User annotations per engine
- **maintenance**: Scheduled maintenance blocks
- **custom_alerts**: Custom alert rules per engine
- **alert_ack**: Alert acknowledgments

All collections use `engine_id` as the linking field (except alerts which use `alert_id`).

## 🔒 Environment Configuration

Create `.env` file from `.env.example`:
```
MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/RUL
MONGODB_DB=RUL
DATA_DIR=./data
PORT=8000
CORS_ORIGINS=http://localhost:5173
```

## 📈 Model Training

The ensemble consists of:
1. **5 Snapshot Models**: Trained at different epochs for diversity
2. **Best Model**: Full convergence model

All models use:
- GRU layers with attention mechanism
- Per-condition StandardScaler normalization
- 12 engineered features per sensor
- Test-Time Augmentation (TTA) for inference

## 📝 API Endpoints

### Predictions
- `POST /api/predict` - Single file prediction
- `POST /api/predict-batch` - Multiple file prediction

### Engine Management
- `GET /api/engines` - Fleet data
- `GET /api/engines/{engine_id}` - Engine details
- `POST /api/engines/{engine_id}/notes` - Add note
- `GET /api/engines/{engine_id}/notes` - Get notes

### Alerts & Maintenance
- `GET /api/alerts` - All alerts
- `POST /api/alerts/acknowledge` - Acknowledge alert
- `POST /api/maintenance/schedule` - Schedule maintenance

### Analytics
- `GET /api/model/metrics` - Model performance stats
- `GET /api/fleet/status` - Fleet health summary

## 🐛 Troubleshooting

### Memory Issues
If encountering memory errors during startup:
- Check available RAM (4GB minimum recommended)
- Reduce batch size in preprocessing
- Enable chunked scaling in config

### Database Connection
- Verify MongoDB URI in `.env`
- Check network access in MongoDB Atlas
- Ensure credentials are correct

### Model Loading
- Verify `.keras` files exist in models directory
- Check TensorFlow/Keras versions match requirements

## 📚 Documentation

- **Chapter 6**: Dataset and Database Design documentation
- `backend/` - API and data processing code
- `frontend/` - React components and UI
- `data/` - NASA C-MAPSS datasets

## 🔄 Data Flow

```
Raw Sensor Data → Upload/Load → Preprocessing → 
  Prediction (6-model ensemble) → Database Persistence → 
  Dashboard Display → User Interactions → 
  Watchlist/Notes/Maintenance → Database Updates
```

## 🤝 Contributing

Feel free to submit issues and enhancement requests!

## 📄 License

MIT License

## 👤 Author

**Mitul Mistry**
- GitHub: [@Mitul39](https://github.com/Mitul39)
- Email: mistry.mitul1@gmail.com

## 🙏 Acknowledgments

- NASA C-MAPSS dataset providers
- TensorFlow/Keras community
- MongoDB for scalable database solutions
