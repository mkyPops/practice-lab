// Package main implements a minimal in-process, cron-style task scheduler.
// It supports one-shot tasks (run once after a delay) and recurring tasks
// (run repeatedly at a fixed interval), both of which can be cancelled
// cooperatively via context. Stop() cancels all outstanding tasks and
// blocks until they have returned, making shutdown deterministic.
package main

import (
	"context"
	"fmt"
	"sync"
	"time"
)

// Scheduler manages a set of goroutines running scheduled tasks.
type Scheduler struct {
	ctx    context.Context
	cancel context.CancelFunc
	wg     sync.WaitGroup
}

// NewScheduler creates a Scheduler whose tasks are tied to parent's lifetime.
func NewScheduler(parent context.Context) *Scheduler {
	ctx, cancel := context.WithCancel(parent)
	return &Scheduler{ctx: ctx, cancel: cancel}
}

// ScheduleOnce runs fn once after delay, unless the scheduler is stopped first.
func (s *Scheduler) ScheduleOnce(delay time.Duration, fn func(context.Context)) {
	s.wg.Add(1)
	go func() {
		defer s
