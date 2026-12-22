import time
import threading
import bounded_buffer
from bounded_buffer import BoundedBuffer

# Turn off printing inside the buffer so it does not affect timing
bounded_buffer.VERBOSE = False

# Default workload (same for sequential and multithreaded)
TOTAL_TASKS = 1000
BUFFER_CAPACITY = 10
NUMBER_OF_PRODUCERS = 3
NUMBER_OF_CONSUMERS = 3

# Simulated processing time per task (seconds).
# Used in BOTH versions so the comparison is fair.
WORK_TIME = 0.001


def process_task(task):
    """Simulate real work (I/O-like) for every task."""
    time.sleep(WORK_TIME)


# -----------------------------
# 1. Sequential Version
# -----------------------------
def sequential_test(total_tasks=TOTAL_TASKS):

    tasks = []

    start_time = time.perf_counter()

    # Producer
    for i in range(total_tasks):
        tasks.append(f"Task-{i}")

    # Consumer
    while tasks:
        task = tasks.pop(0)
        process_task(task)

    end_time = time.perf_counter()

    return end_time - start_time


# -----------------------------
# 2. Multithreaded Version
# -----------------------------
def multithreaded_test(
    num_producers=NUMBER_OF_PRODUCERS,
    num_consumers=NUMBER_OF_CONSUMERS,
    buffer_capacity=BUFFER_CAPACITY,
    total_tasks=TOTAL_TASKS,
):

    buffer = BoundedBuffer(buffer_capacity)
    completed_tasks = []
    completed_lock = threading.Lock()

    tasks_per_producer = total_tasks // num_producers
    extra_tasks = total_tasks % num_producers

    def producer_work(producer_id, task_count):
        for i in range(task_count):
            buffer.put(f"Task-{producer_id}-{i}")

    def consumer_work():
        while True:
            task = buffer.get()

            if task is None:
                break

            process_task(task)

            with completed_lock:
                completed_tasks.append(task)

    consumers = [
        threading.Thread(target=consumer_work)
        for _ in range(num_consumers)
    ]

    producers = []

    for i in range(num_producers):
        count = tasks_per_producer + (1 if i < extra_tasks else 0)
        producers.append(
            threading.Thread(
                target=producer_work,
                args=(i + 1, count)
            )
        )

    start_time = time.perf_counter()

    for c in consumers:
        c.start()

    for p in producers:
        p.start()

    for p in producers:
        p.join()

    # Stop all consumers
    for _ in consumers:
        buffer.put(None)

    for c in consumers:
        c.join()

    end_time = time.perf_counter()

    if len(completed_tasks) != total_tasks:
        raise RuntimeError("Some tasks were not completed!")

    return end_time - start_time


# -----------------------------
# 3. Run Benchmark
# -----------------------------
if __name__ == "__main__":

    print("\n--- PERFORMANCE BENCHMARK ---")
    print("Total tasks:", TOTAL_TASKS)
    print("Producers:", NUMBER_OF_PRODUCERS, "| Consumers:", NUMBER_OF_CONSUMERS)
    print("Buffer capacity:", BUFFER_CAPACITY)
    print("Simulated work per task:", WORK_TIME, "seconds")

    sequential_time = sequential_test()
    parallel_time = multithreaded_test()

    sequential_throughput = TOTAL_TASKS / sequential_time
    parallel_throughput = TOTAL_TASKS / parallel_time

    print("\nSequential Execution Time:", round(sequential_time, 6), "seconds")
    print("Multithreaded Execution Time:", round(parallel_time, 6), "seconds")

    print("\nSequential Throughput:", round(sequential_throughput, 2), "tasks/second")
    print("Multithreaded Throughput:", round(parallel_throughput, 2), "tasks/second")

    print("\nSpeedup:", round(sequential_time / parallel_time, 2), "x")

    print("\nBenchmark completed successfully!")