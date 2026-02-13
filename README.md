# ⚡ Real-Time System Health Monitor

A production-ready, real-time system health monitoring dashboard with beautiful visualizations and AI-ready architecture.

![System Health Monitor](https://img.shields.io/badge/Status-Production%20Ready-success)
![Python](https://img.shields.io/badge/Python-3.8+-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109.0-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

## 🌟 Features

- **Real-Time Monitoring**: Live system metrics streaming via WebSockets
- **Comprehensive Metrics**: CPU, Memory, Disk, Network, and Process monitoring
- **Beautiful UI**: Modern glassmorphism design with smooth animations
- **Interactive Charts**: Historical data visualization with Chart.js
- **Smart Alerts**: Configurable thresholds with visual and audio notifications
- **Auto-Reconnection**: Resilient WebSocket connection with automatic recovery
- **AI-Ready**: Architecture designed for AI agent integration

## 📊 Monitored Metrics

### CPU
- Overall usage percentage
- Per-core usage
- Current frequency
- Core and thread count

### Memory
- RAM usage and availability
- Swap memory statistics
- Real-time percentage tracking

### Disk
- Multi-partition support
- Usage statistics per partition
- Read/write I/O metrics

### Network
- Real-time upload/download speeds
- Total bytes sent/received
- Packet statistics

### Processes
- Top 10 processes by CPU usage
- Memory consumption per process
- Process status tracking

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Modern web browser (Chrome, Firefox, Edge, Safari)

### Installation

1. **Clone or navigate to the project directory**
   ```bash
   cd "d:/rupon121/4th semester/AIML/AIML Projects/Real Time AI AIGENT"
   ```

2. **Install Python dependencies**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

3. **Configure environment (optional)**
   ```bash
   # Copy example environment file
   cp ../.env.example ../.env
   
   # Edit .env to customize alert thresholds
   ```

### Running the Application

1. **Start the Backend Server**
   ```bash
   cd backend
   python main.py
   ```
   
   The server will start on `http://localhost:8000`

2. **Open the Frontend Dashboard**
   
   Simply open `frontend/index.html` in your web browser, or serve it with a local server:
   
   ```bash
   # Using Python's built-in server
   cd frontend
   python -m http.server 3000
   ```
   
   Then navigate to `http://localhost:3000`

## 🎨 Dashboard Preview

The dashboard features:
- **Header**: Connection status and system overview
- **Metric Cards**: Real-time CPU, Memory, and Network stats
- **Charts**: Historical trends with smooth animations
- **Disk Usage**: Multi-partition visualization
- **Process Table**: Top resource-consuming processes
- **System Info**: Platform and hardware details
- **Alerts**: Real-time notifications for threshold violations

## ⚙️ Configuration

### Alert Thresholds

Edit `.env` file to customize alert thresholds:

```env
# CPU Thresholds
CPU_WARNING_THRESHOLD=70
CPU_CRITICAL_THRESHOLD=85

# Memory Thresholds
MEMORY_WARNING_THRESHOLD=75
MEMORY_CRITICAL_THRESHOLD=90

# Disk Thresholds
DISK_WARNING_THRESHOLD=80
DISK_CRITICAL_THRESHOLD=95

# Update Interval (seconds)
METRICS_UPDATE_INTERVAL=1
```

### Server Configuration

```env
HOST=0.0.0.0
PORT=8000
```

## 📡 API Endpoints

### REST Endpoints

- `GET /` - API information
- `GET /api/health` - Health check
- `GET /api/system` - Static system information
- `GET /api/metrics` - Current metrics snapshot
- `GET /api/alerts` - Active alerts and history

### WebSocket Endpoint

- `WS /ws` - Real-time metrics streaming

## 🏗️ Architecture

```
Real Time AI AIGENT/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── system_monitor.py    # Metrics collection
│   ├── alert_system.py      # Alert management
│   └── requirements.txt     # Python dependencies
├── frontend/
│   ├── index.html          # Dashboard structure
│   ├── styles.css          # Premium design system
│   └── app.js              # WebSocket client & charts
├── .env.example            # Configuration template
├── .gitignore             # Git ignore rules
└── README.md              # This file
```

## 🤖 AI Integration

This system is designed to support AI agent integration:

1. **Resource Awareness**: AI agents can query system resources before executing heavy tasks
2. **Adaptive Behavior**: Agents can adjust their behavior based on available resources
3. **Predictive Analytics**: Historical data enables prediction of resource availability
4. **Automated Scaling**: Trigger scaling decisions based on system load

### Example AI Integration

```python
import requests

# Check if system has enough resources for AI task
response = requests.get('http://localhost:8000/api/metrics')
metrics = response.json()['metrics']

if metrics['cpu']['overall'] < 70 and metrics['memory']['percent'] < 80:
    # Safe to run AI task
    run_ai_model()
else:
    # Wait or scale resources
    schedule_for_later()
```

## 🔧 Troubleshooting

### WebSocket Connection Issues

- Ensure backend server is running on port 8000
- Check firewall settings
- Verify `WS_URL` in `frontend/app.js` matches your backend address

### High CPU Usage from Monitor

- Increase `METRICS_UPDATE_INTERVAL` in `.env` (default: 1 second)
- Reduce chart data points in `app.js` (MAX_DATA_POINTS)

### Missing Metrics

- Some metrics require elevated permissions (run as administrator)
- Certain disk partitions may be inaccessible

## 📦 Deployment

### Production Deployment

1. **Backend**: Deploy with systemd, Docker, or cloud services (AWS, Azure, GCP)
2. **Frontend**: Serve via Nginx, Apache, or CDN
3. **Security**: Configure CORS, use HTTPS, implement authentication

### Docker Deployment (Optional)

```dockerfile
# Example Dockerfile for backend
FROM python:3.9-slim
WORKDIR /app
COPY backend/requirements.txt .
RUN pip install -r requirements.txt
COPY backend/ .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 🛡️ Security Considerations

- **CORS**: Configure specific origins in production (not `*`)
- **Authentication**: Add authentication for sensitive deployments
- **HTTPS**: Use SSL/TLS for production deployments
- **Rate Limiting**: Implement rate limiting for API endpoints

## 📝 License

MIT License - feel free to use this project for your AI agent applications!

## 🤝 Contributing

Contributions are welcome! This project is designed to be extensible for various AI agent use cases.

## 📧 Support

For issues or questions, please open an issue in the project repository.

---

**Built with ❤️ for Real-Time AI Agents**
