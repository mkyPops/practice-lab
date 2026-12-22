// A minimal, thread-safe, append-only in-memory event store.
// Supports appending events per stream, replaying them, taking/restoring
// snapshots, and reconstituting aggregates by folding events over a seed state.

import java.util.*;
import java.util.concurrent.*;
import java.util.function.*;

public final class SimpleEventStore {

    /** A single recorded event with stream position metadata. */
    public record EventEnvelope(String streamId, long version, Object event, long timestamp) {}

    /** A point-in-time snapshot of an aggregate's state. */
    public record Snapshot<T>(long version, T state) {}

    private final Map<String, List<EventEnvelope>> streams = new ConcurrentHashMap<>();
    private final Map<String, Snapshot<?>> snapshots = new ConcurrentHashMap<>();

    /** Appends an event to a stream; returns the assigned (1-based) version. */
    public long append(String streamId, Object event) {
        List<EventEnvelope> stream = streams.computeIfAbsent(streamId, k -> new ArrayList<>());
        synchronized (stream) {
            long version = stream.size() + 1L;
            stream.add(new EventEnvelope(streamId, version, event, System.currentTimeMillis()));
            return version;
        }
    }

    /** Replays events in a stream strictly after the given version (0 = from start). */
    public List<EventEnvelope> replay(String streamId, long afterVersion) {
        List<EventEnvelope> stream = streams.getOrDefault(streamId, List.of());
        synchronized (stream) {
            List<EventEnvelope> result = new ArrayList<>();
            for (EventEnvelope e : stream) {
                if (e.version() > afterVersion) result.add(e);
            }
            return result;
        }
    }

    public <T> void saveSnapshot(String streamId, long version, T state) {
        snapshots.put(streamId, new Snapshot<>(version, state));
    }

    @SuppressWarnings("unchecked")
    public <T> Optional<Snapshot<T>> loadSnapshot(String streamId) {
        return Optional.ofNullable((Snapshot<T>) snapshots.get(streamId));
    }

    /**
     * Reconstitutes an aggregate by starting from the latest snapshot (if any)
     * and folding subsequent events over the state using the provided applier.
     */
    public <T> T reconstitute(String streamId, Supplier<T> seed, BiFunction
