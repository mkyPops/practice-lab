"""
Async task queue built on asyncio.Queue.

Producers submit coroutine-producing callables via `submit()`, which blocks
(providing backpressure) once the queue reaches its configured capacity.
A pool of worker coroutines pulls tasks and executes them. On shutdown,
the queue stops accepting new work and waits for in-flight and already
queued tasks to finish (graceful drain) before returning.
"""

import asyncio
import logging
from typing import Awaitable, Callable

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
log = logging.getLogger("task_queue")

Task = Callable[[], Awaitable[None]]


class AsyncTaskQueue:
    def __init__(self, num_workers: int = 4, max_queue_size: int = 100):
        self._queue: asyncio.Queue[Task | None] = asyncio.Queue(maxsize=max_queue_size)
        self._workers: list[asyncio.Task] = []
        self._closed = False

        for i in range(num_workers):
            self._workers.append(asyncio.create_task(self._worker(i)))

    async def submit(self, task: Task) -> None:
        """Enqueue a task; blocks when the queue is full (backpressure)."""
        if self._closed:
            raise RuntimeError("cannot submit to a closed task queue")
        await self._queue.put(task)

    async def _worker(self, worker_id: int) -> None:
        while True:
            task = await self._queue.get()
            if task is None:  # sentinel: time to stop
                self._queue.task_done()
                break
            try:
                await task()
            except Exception:
                log.exception("worker %d: task raised an exception", worker_id)
            finally:
                self._queue.task_done()

    async def shutdown(self) -> None:
        """Stop accepting new tasks, drain the queue, then stop workers."""
        self._closed = True

        # Wait for all currently queued (and in-flight) tasks to complete.
        await self._queue.join()

        # Wake each worker with a sentinel so it can exit cleanly.
        for _ in self._workers:
            await self._queue.put(None)
        await asyncio.gather(*self._workers)


async def main() -> None:
    queue = AsyncTaskQueue(num_workers=3, max_queue_size=5)

    async def make_task(n: int) -> Awaitable[None]:
        async def job() -> None:
            await asyncio.sleep(0.1)
            log.info("completed task %d", n)
        return job

    for i in range(10):
        await queue.submit(await make_task(i))

    await queue.shutdown()
    log.info("all tasks drained, queue shut down")


if __name__ == "__main__":
    asyncio.run(main())
