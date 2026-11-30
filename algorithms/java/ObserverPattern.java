// ObserverPattern.java
// A thread-safe, generic implementation of the Observer pattern.
// Supports typed events, multiple subscribers per event type, and
// unsubscribe via a Subscription handle returned at registration time.

import java.util.List;
import java.util.concurrent.CopyOnWriteArrayList;

public final class ObserverPattern {

    // Functional interface representing a listener for events of type T.
    @FunctionalInterface
    public interface Observer<T> {
        void onEvent(T event);
    }

    // Handle returned on subscription, allowing the caller to stop listening.
    public interface Subscription {
        void unsubscribe();
    }

    // Publisher for a single event type T. Multiple observers may subscribe
    // independently, and each receives every published event in order.
    public static final class EventPublisher<T> {
        // CopyOnWriteArrayList allows safe iteration during concurrent publish/unsubscribe.
        private final List<Observer<T>> observers = new CopyOnWriteArrayList<>();

        public Subscription subscribe(Observer<T> observer) {
            if (observer == null) {
                throw new IllegalArgumentException("observer must not be null");
            }
            observers.add(observer);
            return () -> observers.remove(observer);
        }

        public void publish(T event) {
            for (Observer<T> observer : observers) {
                observer.onEvent(event);
            }
        }

        public int subscriberCount() {
            return observers.size();
        }
    }

    // Demonstration of typed events with independent publishers.
    public static void main(String[] args) {
        EventPublisher<String> messages = new EventPublisher<>();
        EventPublisher<Integer> counters = new EventPublisher<>();

        Subscription logSub = messages.subscribe(msg -> System.out.println("Log: " + msg));
        Subscription alertSub = messages.subscribe(msg -> System.out.println("Alert: " + msg.toUpperCase()));
        Subscription counterSub = counters.subscribe(n -> System.out.println("Counter received: " + n));

        messages.publish("system started");
        counters.publish(42);

        // Unsubscribe the alert observer; it should no longer receive events.
        alertSub.unsubscribe();
        messages.publish("second message");

        logSub.unsubscribe();
        counterSub.unsubscribe();

        System.out.println("Remaining message subscribers: " + messages.subscriberCount());
        System.out.println("Remaining counter subscribers: " + counters.subscriberCount());
    }
}
