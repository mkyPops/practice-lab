// Package main implements a simple in-process, generic, typed event bus.
// Consumers subscribe to receive events of a specific type, producers publish
// events, and delivery to each subscriber happens asynchronously via its own
// goroutine so that a slow or blocked subscriber never stalls the publisher
// or other subscribers.
package main

import (
	"fmt"
	"sync"
)

// EventBus delivers events of type T to subscribers asynchronously.
type EventBus[T any] struct {
	mu          sync.Mutex
	subscribers map[int]chan T
	nextID      int
}

// NewEventBus creates a ready-to-use event bus.
func NewEventBus[T any]() *EventBus[T] {
	return &EventBus[T]{subscribers: make(map[int]chan T)}
}

// Subscribe registers a new listener and returns its id (for Unsubscribe)
// and a receive-only channel of delivered events.
func (b *EventBus[T]) Subscribe(bufferSize int) (int, <-chan T) {
	b.mu.Lock()
	defer b.mu.Unlock()

	id := b.nextID
	b.nextID++
	ch := make(chan T, bufferSize)
	b.subscribers[id] = ch
	return id, ch
}

// Unsubscribe removes a subscriber and closes its channel, releasing resources.
func (b *EventBus[T]) Unsubscribe(id int) {
	b.mu.Lock()
	defer b.mu.Unlock()

	if ch, ok := b.subscribers[id]; ok {
		close(ch)
		delete(b.subscribers, id)
	}
}

// Publish fans the event out to every current subscriber. Each delivery runs
// in its own goroutine so a blocked subscriber can't delay others, and the
// subscriber list is snapshotted under lock to avoid races with Unsubscribe.
func (b *EventBus[T]) Publish(event T) {
	b.mu.Lock()
	chans := make([]chan T, 0, len(b.subscribers))
	for _, ch := range b.subscribers {
		chans = append(chans, ch)
	}
	b.mu.Unlock()

	for _, ch := range chans {
		go func(c chan T) {
			defer func() { recover() }() // guard against send on closed channel
			c <- event
		}(ch)
	}
}

func main() {
	bus := NewEventBus[string]()

	id, events := bus.Subscribe(10)
	var wg sync.WaitGroup
	wg.Add(1)
	go func() {
		defer wg.Done()
		for e := range events {
			fmt.Println("received:", e)
		}
	}()

	bus.Publish("hello")
	bus.Publish("world")

	bus.Unsubscribe(id)
	wg.Wait()
}
