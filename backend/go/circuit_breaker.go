// Package main implements a simple circuit breaker that wraps an HTTP
// client, protecting callers from repeatedly hitting a failing endpoint.
// It supports three states: closed (normal operation), open (fast-fail
// after too many consecutive failures), and half-open (a single trial
// request is allowed through after a timeout to probe recovery).
package main

import (
	"fmt"
	"net/http"
	"sync"
	"time"
)

type state int

const (
	closed state = iota
	open
	halfOpen
)

// CircuitBreaker wraps an http.Client with failure-threshold based tripping.
type CircuitBreaker struct {
	client           *http.Client
	failureThreshold int
	openTimeout      time.Duration

	mu          sync.Mutex
	state       state
	failures    int
	openedAt    time.Time
}

// NewCircuitBreaker creates a breaker around the given client.
func NewCircuitBreaker(client *http.Client, failureThreshold int, openTimeout time.Duration) *CircuitBreaker {
	return &CircuitBreaker{
		client:           client,
		failureThreshold: failureThreshold,
		openTimeout:      openTimeout,
		state:            closed,
	}
}

// Do executes the request, applying circuit breaker logic.
func (cb *CircuitBreaker) Do(req *http.Request) (*http.Response, error) {
	cb.mu.Lock()
	switch cb.state {
	case open:
		// Allow a single probe request once the timeout has elapsed.
		if time.Since(cb.openedAt) >= cb.openTimeout {
			cb.state = halfOpen
		} else {
			cb.mu.Unlock()
			return nil, fmt.Errorf("circuit breaker is open")
		}
	}
	cb.mu.Unlock()

	resp, err := cb.client.Do(req)

	cb.mu.Lock()
	defer cb.mu.Unlock()

	// Treat network errors or 5xx responses as failures.
	if err != nil || (resp != nil && resp.StatusCode >= 500) {
		cb.failures++
		if cb.state == halfOpen || cb.failures >= cb.failureThreshold {
			cb.state = open
			cb.openedAt = time.Now()
		}
		return resp, err
	}

	// Success: reset state to fully closed.
	cb.failures = 0
	cb.state = closed
	return resp, nil
}

func main() {
	cb := NewCircuitBreaker(http.DefaultClient, 3, 5*time.Second)

	req, err := http.NewRequest(http.MethodGet, "https://example.com", nil)
	if err != nil {
		fmt.Println("request build error:", err)
		return
	}

	resp, err := cb.Do(req)
	if err != nil {
		fmt.Println("call failed:", err)
		return
	}
	defer resp.Body.Close()
	fmt.Println("status:", resp.StatusCode)
}
