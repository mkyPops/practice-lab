// Package main implements a simple HTTP server instrumented with Prometheus
// metrics: a request counter, a latency histogram, and an in-flight gauge.
// Metrics are exposed on /metrics for scraping, and a sample handler on /work
// simulates request processing to generate metric data.
package main

import (
	"log"
	"math/rand"
	"net/http"
	"time"

	"github.com/prometheus/client_golang/prometheus"
	"github.com/prometheus/client_golang/prometheus/promauto"
	"github.com/prometheus/client_golang/prometheus/promhttp"
)

var (
	requestCount = promauto.NewCounterVec(
		prometheus.CounterOpts{
			Name: "http_requests_total",
			Help: "Total number of HTTP requests processed.",
		},
		[]string{"path", "status"},
	)

	requestLatency = promauto.NewHistogramVec(
		prometheus.HistogramOpts{
			Name:    "http_request_duration_seconds",
			Help:    "Histogram of request latencies.",
			Buckets: prometheus.DefBuckets,
		},
		[]string{"path"},
	)

	inFlightRequests = promauto.NewGauge(
		prometheus.GaugeOpts{
			Name: "http_requests_in_flight",
			Help: "Current number of in-flight HTTP requests.",
		},
	)
)

// workHandler simulates request processing with variable latency.
func workHandler(w http.ResponseWriter, r *http.Request) {
	inFlightRequests.Inc()
	defer inFlightRequests.Dec()

	start := time.Now()

	// Simulate variable processing time.
	time.Sleep(time.Duration(rand.Intn(200)) * time.Millisecond)

	status := http.StatusOK
	w.WriteHeader(status)
	w.Write([]byte("work done\n"))

	duration := time.Since(start).Seconds()
	requestLatency.WithLabelValues(r.URL.Path).Observe(duration)
	requestCount.WithLabelValues(r.URL.Path, http.StatusText(status)).Inc()
}

func main() {
	http.HandleFunc("/work", workHandler)
	http.Handle("/metrics", promhttp.Handler())

	log.Println("listening on :8080")
	if err := http.ListenAndServe(":8080", nil); err != nil {
		log.Fatalf("server failed: %v", err)
	}
}
