/**
 * Real-Time System Health Monitor - Frontend Application
 * WebSocket client with Chart.js visualizations
 */

// Configuration
const WS_URL = 'ws://localhost:8000/ws';
const MAX_DATA_POINTS = 60; // Keep last 60 data points

// State
let ws = null;
let reconnectInterval = null;
let charts = {};
let chartData = {
    cpu: [],
    memory: [],
    networkUp: [],
    networkDown: [],
    timestamps: []
};

// Initialize on page load
document.addEventListener('DOMContentLoaded', () => {
    initializeCharts();
    connectWebSocket();
});

/**
 * WebSocket Connection Management
 */
function connectWebSocket() {
    updateConnectionStatus(false, 'Connecting...');
    
    ws = new WebSocket(WS_URL);
    
    ws.onopen = () => {
        console.log('✅ WebSocket connected');
        updateConnectionStatus(true, 'Connected');
        clearInterval(reconnectInterval);
    };
    
    ws.onmessage = (event) => {
        const message = JSON.parse(event.data);
        handleWebSocketMessage(message);
    };
    
    ws.onerror = (error) => {
        console.error('❌ WebSocket error:', error);
        updateConnectionStatus(false, 'Error');
    };
    
    ws.onclose = () => {
        console.log('🔌 WebSocket disconnected');
        updateConnectionStatus(false, 'Disconnected');
        
        // Auto-reconnect after 3 seconds
        reconnectInterval = setInterval(() => {
            console.log('🔄 Attempting to reconnect...');
            connectWebSocket();
        }, 3000);
    };
}

/**
 * Handle incoming WebSocket messages
 */
function handleWebSocketMessage(message) {
    switch (message.type) {
        case 'system_info':
            updateSystemInfo(message.data);
            break;
        case 'metrics_update':
            updateMetrics(message.data);
            break;
        default:
            console.warn('Unknown message type:', message.type);
    }
}

/**
 * Update connection status indicator
 */
function updateConnectionStatus(connected, text) {
    const indicator = document.getElementById('statusIndicator');
    const statusText = document.getElementById('statusText');
    
    if (connected) {
        indicator.classList.add('connected');
    } else {
        indicator.classList.remove('connected');
    }
    
    statusText.textContent = text;
}

/**
 * Update system information (static data)
 */
function updateSystemInfo(data) {
    document.getElementById('sysPlatform').textContent = 
        `${data.platform} ${data.platform_release}`;
    document.getElementById('sysHostname').textContent = data.hostname;
    document.getElementById('sysProcessor').textContent = data.processor || 'N/A';
    document.getElementById('sysArchitecture').textContent = data.architecture;
    updateUptime(data.uptime_seconds);
}

/**
 * Update all metrics (real-time data)
 */
function updateMetrics(data) {
    const { metrics, alerts, active_alerts } = data;
    
    // Update CPU
    updateCPU(metrics.cpu);
    
    // Update Memory
    updateMemory(metrics.memory);
    
    // Update Network
    updateNetwork(metrics.network);
    
    // Update Disk
    updateDisk(metrics.disk);
    
    // Update Processes
    updateProcesses(metrics.processes);
    
    // Update Uptime
    updateUptime(metrics.system.uptime_seconds);
    
    // Update Charts
    updateChartData(metrics);
    
    // Handle Alerts
    if (alerts && alerts.length > 0) {
        alerts.forEach(alert => showAlert(alert));
    }
}

/**
 * Update CPU metrics
 */
function updateCPU(cpu) {
    const percent = cpu.overall;
    document.getElementById('cpuValue').textContent = `${percent}%`;
    document.getElementById('cpuCores').textContent = cpu.cores;
    document.getElementById('cpuThreads').textContent = cpu.threads;
    document.getElementById('cpuFreq').textContent = 
        `${cpu.frequency.current.toFixed(0)} MHz`;
    
    // Update progress bar
    const progressBar = document.getElementById('cpuProgress');
    progressBar.style.width = `${percent}%`;
    progressBar.className = 'progress-fill';
    
    if (percent >= 85) {
        progressBar.classList.add('danger');
    } else if (percent >= 70) {
        progressBar.classList.add('warning');
    }
}

/**
 * Update Memory metrics
 */
function updateMemory(memory) {
    const percent = memory.percent;
    document.getElementById('memoryValue').textContent = `${percent}%`;
    document.getElementById('memoryUsed').textContent = formatBytes(memory.used);
    document.getElementById('memoryTotal').textContent = formatBytes(memory.total);
    document.getElementById('memoryAvailable').textContent = formatBytes(memory.available);
    
    // Update progress bar
    const progressBar = document.getElementById('memoryProgress');
    progressBar.style.width = `${percent}%`;
    progressBar.className = 'progress-fill';
    
    if (percent >= 90) {
        progressBar.classList.add('danger');
    } else if (percent >= 75) {
        progressBar.classList.add('warning');
    }
}

/**
 * Update Network metrics
 */
function updateNetwork(network) {
    document.getElementById('networkUpload').textContent = 
        formatBytesPerSecond(network.bytes_sent_per_sec);
    document.getElementById('networkDownload').textContent = 
        formatBytesPerSecond(network.bytes_recv_per_sec);
    document.getElementById('networkSent').textContent = 
        formatBytes(network.bytes_sent);
    document.getElementById('networkReceived').textContent = 
        formatBytes(network.bytes_recv);
}

/**
 * Update Disk metrics
 */
function updateDisk(disk) {
    const diskInfo = document.getElementById('diskInfo');
    diskInfo.innerHTML = '';
    
    disk.partitions.forEach(partition => {
        const diskElement = document.createElement('div');
        diskElement.style.marginBottom = '1rem';
        
        diskElement.innerHTML = `
            <div class="metric-detail">
                <span><strong>${partition.mountpoint}</strong> (${partition.fstype})</span>
                <span>${partition.percent}%</span>
            </div>
            <div class="progress-bar">
                <div class="progress-fill ${getProgressClass(partition.percent)}" 
                     style="width: ${partition.percent}%"></div>
            </div>
            <div class="metric-detail">
                <span>Used: ${formatBytes(partition.used)}</span>
                <span>Free: ${formatBytes(partition.free)}</span>
            </div>
        `;
        
        diskInfo.appendChild(diskElement);
    });
}

/**
 * Update Processes table
 */
function updateProcesses(processes) {
    const tbody = document.getElementById('processTableBody');
    tbody.innerHTML = '';
    
    processes.forEach(proc => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${proc.pid}</td>
            <td>${proc.name}</td>
            <td>${proc.cpu_percent}%</td>
            <td>${proc.memory_percent.toFixed(2)}%</td>
            <td>${proc.status}</td>
        `;
        tbody.appendChild(row);
    });
}

/**
 * Update system uptime
 */
function updateUptime(seconds) {
    const days = Math.floor(seconds / 86400);
    const hours = Math.floor((seconds % 86400) / 3600);
    const minutes = Math.floor((seconds % 3600) / 60);
    
    document.getElementById('sysUptime').textContent = 
        `${days}d ${hours}h ${minutes}m`;
}

/**
 * Initialize Chart.js charts
 */
function initializeCharts() {
    const chartConfig = {
        type: 'line',
        options: {
            responsive: true,
            maintainAspectRatio: false,
            animation: {
                duration: 300
            },
            plugins: {
                legend: {
                    display: true,
                    labels: {
                        color: '#94a3b8'
                    }
                }
            },
            scales: {
                x: {
                    display: false
                },
                y: {
                    beginAtZero: true,
                    grid: {
                        color: 'rgba(255, 255, 255, 0.1)'
                    },
                    ticks: {
                        color: '#94a3b8'
                    }
                }
            }
        }
    };
    
    // CPU Chart
    charts.cpu = new Chart(document.getElementById('cpuChart'), {
        ...chartConfig,
        data: {
            labels: [],
            datasets: [{
                label: 'CPU Usage (%)',
                data: [],
                borderColor: '#00d9ff',
                backgroundColor: 'rgba(0, 217, 255, 0.1)',
                tension: 0.4,
                fill: true
            }]
        }
    });
    
    // Memory Chart
    charts.memory = new Chart(document.getElementById('memoryChart'), {
        ...chartConfig,
        data: {
            labels: [],
            datasets: [{
                label: 'Memory Usage (%)',
                data: [],
                borderColor: '#7c3aed',
                backgroundColor: 'rgba(124, 58, 237, 0.1)',
                tension: 0.4,
                fill: true
            }]
        }
    });
    
    // Network Chart
    charts.network = new Chart(document.getElementById('networkChart'), {
        ...chartConfig,
        data: {
            labels: [],
            datasets: [
                {
                    label: 'Upload (KB/s)',
                    data: [],
                    borderColor: '#10b981',
                    backgroundColor: 'rgba(16, 185, 129, 0.1)',
                    tension: 0.4,
                    fill: true
                },
                {
                    label: 'Download (KB/s)',
                    data: [],
                    borderColor: '#f59e0b',
                    backgroundColor: 'rgba(245, 158, 11, 0.1)',
                    tension: 0.4,
                    fill: true
                }
            ]
        },
        options: {
            ...chartConfig.options,
            scales: {
                ...chartConfig.options.scales,
                y: {
                    ...chartConfig.options.scales.y,
                    ticks: {
                        ...chartConfig.options.scales.y.ticks,
                        callback: function(value) {
                            return value.toFixed(0) + ' KB/s';
                        }
                    }
                }
            }
        }
    });
}

/**
 * Update chart data with new metrics
 */
function updateChartData(metrics) {
    const timestamp = new Date().toLocaleTimeString();
    
    // Add new data
    chartData.timestamps.push(timestamp);
    chartData.cpu.push(metrics.cpu.overall);
    chartData.memory.push(metrics.memory.percent);
    chartData.networkUp.push(metrics.network.bytes_sent_per_sec / 1024); // Convert to KB/s
    chartData.networkDown.push(metrics.network.bytes_recv_per_sec / 1024);
    
    // Limit data points
    if (chartData.timestamps.length > MAX_DATA_POINTS) {
        chartData.timestamps.shift();
        chartData.cpu.shift();
        chartData.memory.shift();
        chartData.networkUp.shift();
        chartData.networkDown.shift();
    }
    
    // Update charts
    charts.cpu.data.labels = chartData.timestamps;
    charts.cpu.data.datasets[0].data = chartData.cpu;
    charts.cpu.update('none');
    
    charts.memory.data.labels = chartData.timestamps;
    charts.memory.data.datasets[0].data = chartData.memory;
    charts.memory.update('none');
    
    charts.network.data.labels = chartData.timestamps;
    charts.network.data.datasets[0].data = chartData.networkUp;
    charts.network.data.datasets[1].data = chartData.networkDown;
    charts.network.update('none');
}

/**
 * Show alert notification
 */
function showAlert(alert) {
    const container = document.getElementById('alertsContainer');
    
    // Check if alert already exists
    const existingAlert = document.getElementById(`alert-${alert.key}`);
    if (existingAlert) return;
    
    const alertElement = document.createElement('div');
    alertElement.id = `alert-${alert.key}`;
    alertElement.className = `alert ${alert.severity}`;
    
    const icon = alert.severity === 'critical' ? '🚨' : 
                 alert.severity === 'warning' ? '⚠️' : 'ℹ️';
    
    alertElement.innerHTML = `
        <div class="alert-icon">${icon}</div>
        <div class="alert-content">
            <div class="alert-message">${alert.message}</div>
            <div class="alert-time">${new Date(alert.timestamp).toLocaleTimeString()}</div>
        </div>
    `;
    
    container.insertBefore(alertElement, container.firstChild);
    
    // Auto-remove after 10 seconds
    setTimeout(() => {
        alertElement.style.animation = 'fadeOut 0.3s ease';
        setTimeout(() => alertElement.remove(), 300);
    }, 10000);
}

/**
 * Utility Functions
 */
function formatBytes(bytes) {
    if (bytes === 0) return '0 B';
    const k = 1024;
    const sizes = ['B', 'KB', 'MB', 'GB', 'TB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
}

function formatBytesPerSecond(bytes) {
    return formatBytes(bytes) + '/s';
}

function getProgressClass(percent) {
    if (percent >= 90) return 'danger';
    if (percent >= 75) return 'warning';
    return '';
}
