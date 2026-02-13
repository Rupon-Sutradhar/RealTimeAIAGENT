"""
System Monitor Module
Collects real-time system metrics using psutil
"""
import psutil
import platform
from datetime import datetime
from typing import Dict, List, Any


class SystemMonitor:
    """Monitors system resources and provides real-time metrics"""
    
    def __init__(self):
        self.boot_time = datetime.fromtimestamp(psutil.boot_time())
    
    def get_cpu_info(self) -> Dict[str, Any]:
        """Get CPU usage information"""
        cpu_percent = psutil.cpu_percent(interval=0.1)
        cpu_per_core = psutil.cpu_percent(interval=0.1, percpu=True)
        cpu_freq = psutil.cpu_freq()
        
        return {
            "overall": round(cpu_percent, 2),
            "per_core": [round(core, 2) for core in cpu_per_core],
            "cores": psutil.cpu_count(logical=False),
            "threads": psutil.cpu_count(logical=True),
            "frequency": {
                "current": round(cpu_freq.current, 2) if cpu_freq else 0,
                "min": round(cpu_freq.min, 2) if cpu_freq else 0,
                "max": round(cpu_freq.max, 2) if cpu_freq else 0
            }
        }
    
    def get_memory_info(self) -> Dict[str, Any]:
        """Get memory usage information"""
        virtual_mem = psutil.virtual_memory()
        swap_mem = psutil.swap_memory()
        
        return {
            "total": virtual_mem.total,
            "available": virtual_mem.available,
            "used": virtual_mem.used,
            "percent": round(virtual_mem.percent, 2),
            "swap": {
                "total": swap_mem.total,
                "used": swap_mem.used,
                "percent": round(swap_mem.percent, 2)
            }
        }
    
    def get_disk_info(self) -> Dict[str, Any]:
        """Get disk usage and I/O information"""
        partitions = []
        for partition in psutil.disk_partitions():
            try:
                usage = psutil.disk_usage(partition.mountpoint)
                partitions.append({
                    "device": partition.device,
                    "mountpoint": partition.mountpoint,
                    "fstype": partition.fstype,
                    "total": usage.total,
                    "used": usage.used,
                    "free": usage.free,
                    "percent": round(usage.percent, 2)
                })
            except PermissionError:
                continue
        
        disk_io = psutil.disk_io_counters()
        
        return {
            "partitions": partitions,
            "io": {
                "read_bytes": disk_io.read_bytes if disk_io else 0,
                "write_bytes": disk_io.write_bytes if disk_io else 0,
                "read_count": disk_io.read_count if disk_io else 0,
                "write_count": disk_io.write_count if disk_io else 0
            }
        }
    
    def get_network_info(self) -> Dict[str, Any]:
        """Get network I/O information"""
        net_io = psutil.net_io_counters()
        
        return {
            "bytes_sent": net_io.bytes_sent,
            "bytes_recv": net_io.bytes_recv,
            "packets_sent": net_io.packets_sent,
            "packets_recv": net_io.packets_recv,
            "errors_in": net_io.errin,
            "errors_out": net_io.errout,
            "drops_in": net_io.dropin,
            "drops_out": net_io.dropout
        }
    
    def get_process_info(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get top processes by CPU and memory usage"""
        processes = []
        for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent', 'status']):
            try:
                pinfo = proc.info
                processes.append({
                    "pid": pinfo['pid'],
                    "name": pinfo['name'],
                    "cpu_percent": round(pinfo['cpu_percent'] or 0, 2),
                    "memory_percent": round(pinfo['memory_percent'] or 0, 2),
                    "status": pinfo['status']
                })
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass
        
        # Sort by CPU usage and get top N
        processes.sort(key=lambda x: x['cpu_percent'], reverse=True)
        return processes[:limit]
    
    def get_system_info(self) -> Dict[str, Any]:
        """Get general system information"""
        return {
            "platform": platform.system(),
            "platform_release": platform.release(),
            "platform_version": platform.version(),
            "architecture": platform.machine(),
            "hostname": platform.node(),
            "processor": platform.processor(),
            "boot_time": self.boot_time.isoformat(),
            "uptime_seconds": (datetime.now() - self.boot_time).total_seconds()
        }
    
    def get_all_metrics(self) -> Dict[str, Any]:
        """Get all system metrics in one call"""
        return {
            "timestamp": datetime.now().isoformat(),
            "cpu": self.get_cpu_info(),
            "memory": self.get_memory_info(),
            "disk": self.get_disk_info(),
            "network": self.get_network_info(),
            "processes": self.get_process_info(),
            "system": self.get_system_info()
        }
