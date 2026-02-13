"""
Real-Time System Health Monitor - FastAPI Backend
Provides WebSocket streaming of system metrics and REST endpoints
"""
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import asyncio
import os
from dotenv import load_dotenv
from system_monitor import SystemMonitor
from alert_system import AlertSystem

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="System Health Monitor API",
    description="Real-time system metrics monitoring with WebSocket support",
    version="1.0.0"
)

# CORS middleware for frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize monitoring components
monitor = SystemMonitor()
alert_system = AlertSystem(
    cpu_warning=float(os.getenv("CPU_WARNING_THRESHOLD", 70)),
    cpu_critical=float(os.getenv("CPU_CRITICAL_THRESHOLD", 85)),
    memory_warning=float(os.getenv("MEMORY_WARNING_THRESHOLD", 75)),
    memory_critical=float(os.getenv("MEMORY_CRITICAL_THRESHOLD", 90)),
    disk_warning=float(os.getenv("DISK_WARNING_THRESHOLD", 80)),
    disk_critical=float(os.getenv("DISK_CRITICAL_THRESHOLD", 95))
)

# Store previous network stats for calculating rates
previous_network_stats = None


@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "name": "System Health Monitor API",
        "version": "1.0.0",
        "endpoints": {
            "websocket": "/ws",
            "metrics": "/api/metrics",
            "system_info": "/api/system",
            "alerts": "/api/alerts",
            "health": "/api/health"
        }
    }


@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "system-health-monitor"}


@app.get("/api/system")
async def get_system_info():
    """Get static system information"""
    return monitor.get_system_info()


@app.get("/api/metrics")
async def get_current_metrics():
    """Get current system metrics snapshot"""
    metrics = monitor.get_all_metrics()
    alerts = alert_system.check_all_alerts(metrics)
    
    return {
        "metrics": metrics,
        "alerts": alerts
    }


@app.get("/api/alerts")
async def get_alerts():
    """Get active alerts and alert history"""
    return {
        "active": alert_system.get_active_alerts(),
        "history": alert_system.get_alert_history()
    }


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket endpoint for real-time metrics streaming"""
    await websocket.accept()
    
    global previous_network_stats
    
    try:
        # Send initial system info
        system_info = monitor.get_system_info()
        await websocket.send_json({
            "type": "system_info",
            "data": system_info
        })
        
        # Continuous metrics streaming
        update_interval = float(os.getenv("METRICS_UPDATE_INTERVAL", 1))
        
        while True:
            # Collect all metrics
            metrics = monitor.get_all_metrics()
            
            # Calculate network rates (bytes per second)
            if previous_network_stats:
                bytes_sent_rate = (metrics["network"]["bytes_sent"] - 
                                 previous_network_stats["bytes_sent"]) / update_interval
                bytes_recv_rate = (metrics["network"]["bytes_recv"] - 
                                 previous_network_stats["bytes_recv"]) / update_interval
                
                metrics["network"]["bytes_sent_per_sec"] = max(0, bytes_sent_rate)
                metrics["network"]["bytes_recv_per_sec"] = max(0, bytes_recv_rate)
            else:
                metrics["network"]["bytes_sent_per_sec"] = 0
                metrics["network"]["bytes_recv_per_sec"] = 0
            
            previous_network_stats = metrics["network"].copy()
            
            # Check for alerts
            alerts = alert_system.check_all_alerts(metrics)
            
            # Send metrics update
            await websocket.send_json({
                "type": "metrics_update",
                "data": {
                    "metrics": metrics,
                    "alerts": alerts,
                    "active_alerts": alert_system.get_active_alerts()
                }
            })
            
            # Wait before next update
            await asyncio.sleep(update_interval)
            
    except WebSocketDisconnect:
        print("Client disconnected")
    except Exception as e:
        print(f"WebSocket error: {e}")
        await websocket.close()


@app.on_event("startup")
async def startup_event():
    """Run on application startup"""
    print("🚀 System Health Monitor API started")
    print(f"📊 Monitoring system: {monitor.get_system_info()['hostname']}")
    print(f"⚠️  Alert thresholds configured")


@app.on_event("shutdown")
async def shutdown_event():
    """Run on application shutdown"""
    print("👋 System Health Monitor API shutting down")


if __name__ == "__main__":
    import uvicorn
    
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", 8000))
    
    uvicorn.run(
        "main:app",
        host=host,
        port=port,
        reload=True,
        log_level="info"
    )
