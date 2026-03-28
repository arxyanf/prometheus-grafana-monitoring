# 🔍 Prometheus & Grafana Monitoring Stack

A production-style monitoring setup built on a Google Cloud VM, 
demonstrating real-world observability practices.

---

## 🏗️ Architecture
```
Node Exporter  ──►
Python App     ──►  Prometheus  ──►  Alertmanager  ──►  Email 📧
                        │
                     Grafana  ──►  Dashboards 📊
```

---

## 📦 Stack

| Tool | Version | Purpose |
|---|---|---|
| Prometheus | 2.x | Metrics collection & alerting |
| Grafana | 10.x | Visualization & dashboards |
| Alertmanager | 0.26 | Alert routing & email notifications |
| Node Exporter | 1.7 | VM system metrics |
| Python Flask App | - | Custom app metrics |

---

## 📊 What's Monitored

- ✅ CPU Usage %
- ✅ Memory Usage %
- ✅ Disk Usage %
- ✅ Network Traffic (IN/OUT)
- ✅ System Load (1m, 5m, 15m)
- ✅ App Request Rate
- ✅ App Error Rate %
- ✅ Request Latency (p95, p99)
- ✅ Active Users (custom gauge)

---

## 🔔 Alerts Configured

| Alert | Condition | Severity |
|---|---|---|
| HighCPUUsage | CPU > 80% for 2m | Warning |
| LowMemory | Memory < 10% for 2m | Critical |
| InstanceDown | Target unreachable 1m | Critical |

---

## 🐍 Custom Python App Metrics

The Flask app at `app/prometheus_app.py` exposes 3 metric types:

- **Counter** — total requests per endpoint/status
- **Gauge** — current active users  
- **Histogram** — request duration (used for p95/p99 latency)

---

## 📈 Key PromQL Queries Used
```promql
# Request rate per endpoint
sum by(endpoint)(rate(app_requests_total[5m]))

# Error rate %
sum(rate(app_requests_total{status="500"}[5m]))
/ sum(rate(app_requests_total[5m])) * 100

# p95 latency
histogram_quantile(0.95,
  sum by(le, endpoint)(rate(app_request_duration_seconds_bucket[5m]))
)
```

---

## 🚀 How to Run
```bash
# 1. Start Prometheus
./prometheus --config.file=prometheus/prometheus.yml

# 2. Start Alertmanager
./alertmanager --config.file=alertmanager/alertmanager.yml

# 3. Start Node Exporter
./node_exporter

# 4. Start Python App
pip3 install flask prometheus-client
python3 app/prometheus_app.py
```

---

## 👨‍💻 Author

**ARYAN VAISHNAV**  
Internship | LTIMindtree  
Learning Project — March 2026
