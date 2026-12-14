/*
 * RetryTemplate.java
 *
 * A generic, reusable retry mechanism that executes a Callable with a
 * configurable number of attempts, exponential backoff between retries,
 * and a predicate-based filter deciding which exceptions are retryable.
 * Non-retryable exceptions are rethrown immediately without delay.
 */

import java.util.concurrent.Callable;
import java.util.function.Predicate;

public final class RetryTemplate {

    private final int maxAttempts;
    private final long initialDelayMs;
    private final double backoffMultiplier;
    private final long maxDelayMs;
    private final Predicate<Throwable> retryableFilter;

    public RetryTemplate(int maxAttempts, long initialDelayMs, double backoffMultiplier,
                          long maxDelayMs, Predicate<Throwable> retryableFilter) {
        if (maxAttempts < 1) {
            throw new IllegalArgumentException("maxAttempts must be >= 1");
        }
        this.maxAttempts = maxAttempts;
        this.initialDelayMs = initialDelayMs;
        this.backoffMultiplier = backoffMultiplier;
        this.maxDelayMs = maxDelayMs;
        this.retryableFilter = retryableFilter;
    }

    /** Executes the given task, retrying on failures permitted by the filter. */
    public <T> T execute(Callable<T> task) throws Exception {
        long delay = initialDelayMs;
        Exception lastFailure = null;

        for (int attempt = 1; attempt <= maxAttempts; attempt++) {
            try {
                return task.call();
            } catch (Exception ex) {
                lastFailure = ex;

                // Stop immediately if the exception is not eligible for retry.
                if (!retryableFilter.test(ex)) {
                    throw ex;
                }
                // Out of attempts: give up and propagate the last failure.
                if (attempt == maxAttempts) {
                    break;
                }

                sleep(delay);
                delay = Math.min((long) (delay * backoffMultiplier), maxDelayMs);
            }
        }
        throw lastFailure;
    }

    private void sleep(long millis) {
        try {
            Thread.sleep(millis);
        } catch (InterruptedException ie) {
            Thread.currentThread().interrupt();
            throw new RuntimeException("Retry interrupted", ie);
        }
    }

    // Simple demonstration of usage.
    public static void main(String[] args) throws Exception {
        RetryTemplate retry = new RetryTemplate(
                5, 100, 2.0, 2000,
                ex -> ex instanceof java.io.IOException);

        final int[] calls = {0};
        String result = retry.execute(() -> {
            calls[0]++;
            if (calls[0] < 3) {
                throw new java.io.IOException("transient failure #" + calls[0]);
            }
            return "success after " + calls[0] + " attempts";
        });

        System.out.println(result);
    }
}
