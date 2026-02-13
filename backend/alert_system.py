"""
Alert System Module
Manages system health alerts based on configurable thresholds
"""
from datetime import datetime
from typing import Dict, List, Any
from enum import Enum


class AlertSeverity(str, Enum):
    """Alert severity levels"""
    INFO = "info"
    WARNING = "warning"
    CRITICAL = "critical"


class AlertSystem:
    """Manages system alerts and thresholds"""
    
    def __init__(self, 
                 cpu_warning: float = 70.0,
                 cpu_critical: float = 85.0,
                 memory_warning: float = 75.0,
                 memory_critical: float = 90.0,
                 disk_warning: float = 80.0,
                 disk_critical: float = 95.0):
        self.thresholds = {
            "cpu": {"warning": cpu_warning, "critical": cpu_critical},
            "memory": {"warning": memory_warning, "critical": memory_critical},
            "disk": {"warning": disk_warning, "critical": disk_critical}
        }
        self.alert_history: List[Dict[str, Any]] = []
        self.active_alerts: Dict[str, Dict[str, Any]] = {}
    
    def check_cpu_alerts(self, cpu_percent: float) -> List[Dict[str, Any]]:
        """Check CPU usage against thresholds"""
        alerts = []
        alert_key = "cpu_usage"
        
        if cpu_percent >= self.thresholds["cpu"]["critical"]:
            alert = self._create_alert(
                alert_key,
                AlertSeverity.CRITICAL,
                f"CPU usage critical: {cpu_percent}%",
                {"cpu_percent": cpu_percent}
            )
            alerts.append(alert)
        elif cpu_percent >= self.thresholds["cpu"]["warning"]:
            alert = self._create_alert(
                alert_key,
                AlertSeverity.WARNING,
                f"CPU usage high: {cpu_percent}%",
                {"cpu_percent": cpu_percent}
            )
            alerts.append(alert)
        else:
            # Clear alert if it exists
            if alert_key in self.active_alerts:
                del self.active_alerts[alert_key]
        
        return alerts
    
    def check_memory_alerts(self, memory_percent: float) -> List[Dict[str, Any]]:
        """Check memory usage against thresholds"""
        alerts = []
        alert_key = "memory_usage"
        
        if memory_percent >= self.thresholds["memory"]["critical"]:
            alert = self._create_alert(
                alert_key,
                AlertSeverity.CRITICAL,
                f"Memory usage critical: {memory_percent}%",
                {"memory_percent": memory_percent}
            )
            alerts.append(alert)
        elif memory_percent >= self.thresholds["memory"]["warning"]:
            alert = self._create_alert(
                alert_key,
                AlertSeverity.WARNING,
                f"Memory usage high: {memory_percent}%",
                {"memory_percent": memory_percent}
            )
            alerts.append(alert)
        else:
            if alert_key in self.active_alerts:
                del self.active_alerts[alert_key]
        
        return alerts
    
    def check_disk_alerts(self, partitions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Check disk usage against thresholds"""
        alerts = []
        
        for partition in partitions:
            disk_percent = partition.get("percent", 0)
            mountpoint = partition.get("mountpoint", "unknown")
            alert_key = f"disk_usage_{mountpoint}"
            
            if disk_percent >= self.thresholds["disk"]["critical"]:
                alert = self._create_alert(
                    alert_key,
                    AlertSeverity.CRITICAL,
                    f"Disk usage critical on {mountpoint}: {disk_percent}%",
                    {"mountpoint": mountpoint, "disk_percent": disk_percent}
                )
                alerts.append(alert)
            elif disk_percent >= self.thresholds["disk"]["warning"]:
                alert = self._create_alert(
                    alert_key,
                    AlertSeverity.WARNING,
                    f"Disk usage high on {mountpoint}: {disk_percent}%",
                    {"mountpoint": mountpoint, "disk_percent": disk_percent}
                )
                alerts.append(alert)
            else:
                if alert_key in self.active_alerts:
                    del self.active_alerts[alert_key]
        
        return alerts
    
    def check_all_alerts(self, metrics: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Check all metrics against thresholds"""
        all_alerts = []
        
        # Check CPU
        cpu_percent = metrics.get("cpu", {}).get("overall", 0)
        all_alerts.extend(self.check_cpu_alerts(cpu_percent))
        
        # Check Memory
        memory_percent = metrics.get("memory", {}).get("percent", 0)
        all_alerts.extend(self.check_memory_alerts(memory_percent))
        
        # Check Disk
        partitions = metrics.get("disk", {}).get("partitions", [])
        all_alerts.extend(self.check_disk_alerts(partitions))
        
        return all_alerts
    
    def _create_alert(self, key: str, severity: AlertSeverity, 
                     message: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Create an alert and add to history"""
        alert = {
            "key": key,
            "severity": severity.value,
            "message": message,
            "timestamp": datetime.now().isoformat(),
            "data": data
        }
        
        # Update active alerts
        self.active_alerts[key] = alert
        
        # Add to history (limit to last 100 alerts)
        self.alert_history.append(alert)
        if len(self.alert_history) > 100:
            self.alert_history.pop(0)
        
        return alert
    
    def get_active_alerts(self) -> List[Dict[str, Any]]:
        """Get all currently active alerts"""
        return list(self.active_alerts.values())
    
    def get_alert_history(self, limit: int = 50) -> List[Dict[str, Any]]:
        """Get recent alert history"""
        return self.alert_history[-limit:]
    
    def clear_all_alerts(self):
        """Clear all active alerts"""
        self.active_alerts.clear()
