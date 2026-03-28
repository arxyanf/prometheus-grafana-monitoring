from flask import Flask, jsonify
from prometheus_client import Counter, Gauge, Histogram, generate_latest, CONTENT_TYPE_LATEST
import time
import random

app = Flask(__name__)

# ─────────────────────────────────────────
# METRIC 1: COUNTER
# Counts total HTTP requests — only goes UP
# ─────────────────────────────────────────
REQUEST_COUNT = Counter(
    'app_requests_total',                    # metric name
    'Total number of requests received',     # description
    ['method', 'endpoint', 'status']         # labels
)

# ─────────────────────────────────────────
# METRIC 2: GAUGE
# Current active users — can go UP and DOWN
# ─────────────────────────────────────────
ACTIVE_USERS = Gauge(
    'app_active_users',
    'Number of currently active users'
)

# ─────────────────────────────────────────
# METRIC 3: HISTOGRAM
# Measures request duration — tracks distribution
# ─────────────────────────────────────────
REQUEST_LATENCY = Histogram(
    'app_request_duration_seconds',
    'Request duration in seconds',
    ['endpoint'],
    buckets=[0.01, 0.05, 0.1, 0.5, 1.0, 2.0]
)

# ── App Routes ──────────────────────────

@app.route('/')
def home():
    start = time.time()

    # Simulate random latency (0 to 1 second)
    time.sleep(random.uniform(0, 1))

    # Simulate random active users (5 to 50)
    ACTIVE_USERS.set(random.randint(5, 50))

    duration = time.time() - start

    # Record the request
    REQUEST_COUNT.labels(method='GET', endpoint='/', status='200').inc()
    REQUEST_LATENCY.labels(endpoint='/').observe(duration)

    return jsonify({"message": "Hello from monitored app!", "status": "ok"})


@app.route('/slow')
def slow():
    start = time.time()

    # Simulate a slow endpoint (1 to 3 seconds)
    time.sleep(random.uniform(1, 3))

    duration = time.time() - start

    REQUEST_COUNT.labels(method='GET', endpoint='/slow', status='200').inc()
    REQUEST_LATENCY.labels(endpoint='/slow').observe(duration)

    return jsonify({"message": "This was a slow response", "duration": duration})


@app.route('/error')
def error():
    # Simulate an error endpoint
    REQUEST_COUNT.labels(method='GET', endpoint='/error', status='500').inc()
    return jsonify({"message": "Something went wrong!"}), 500


# ── Metrics endpoint for Prometheus ─────
@app.route('/metrics')
def metrics():
    return generate_latest(), 200, {'Content-Type': CONTENT_TYPE_LATEST}


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
