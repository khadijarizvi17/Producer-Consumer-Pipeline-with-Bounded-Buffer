import csv
import statistics

import bounded_buffer
from benchmark import sequential_test, multithreaded_test, TOTAL_TASKS

# No printing during experiments (keeps timing clean)
bounded_buffer.VERBOSE = False

RUNS = 5  # each configuration is run this many times, then averaged

# Experiment A: different producer/consumer combinations (buffer size fixed)
COMBINATIONS = [
    (1, 1),
    (2, 2),
    (3, 3),
    (4, 4),
    (1, 4),   # few producers, many consumers
    (4, 1),   # many producers, few consumers
]
FIXED_BUFFER = 10

# Experiment B: different buffer sizes (3 producers, 3 consumers fixed)
BUFFER_SIZES = [1, 5, 10, 50]
FIXED_PRODUCERS = 3
FIXED_CONSUMERS = 3


def measure(func, *args):
    """Run func RUNS times and return (average, std deviation)."""
    times = [func(*args) for _ in range(RUNS)]
    avg = statistics.mean(times)
    std = statistics.stdev(times) if len(times) > 1 else 0.0
    return avg, std


def main():
    rows = []

    print("Running sequential baseline...")
    seq_avg, seq_std = measure(sequential_test, TOTAL_TASKS)
    rows.append({
        "experiment": "baseline",
        "version": "sequential",
        "producers": 1,
        "consumers": 1,
        "buffer_size": 0,
        "total_tasks": TOTAL_TASKS,
        "avg_time_sec": round(seq_avg, 6),
        "std_time_sec": round(seq_std, 6),
        "throughput_tasks_per_sec": round(TOTAL_TASKS / seq_avg, 2),
        "speedup_vs_sequential": 1.0,
    })
    print(f"  Sequential: {seq_avg:.4f}s")

    # Experiment A
    print("\nExperiment A: producer/consumer combinations")
    for p, c in COMBINATIONS:
        avg, std = measure(multithreaded_test, p, c, FIXED_BUFFER, TOTAL_TASKS)
        rows.append({
            "experiment": "combinations",
            "version": "multithreaded",
            "producers": p,
            "consumers": c,
            "buffer_size": FIXED_BUFFER,
            "total_tasks": TOTAL_TASKS,
            "avg_time_sec": round(avg, 6),
            "std_time_sec": round(std, 6),
            "throughput_tasks_per_sec": round(TOTAL_TASKS / avg, 2),
            "speedup_vs_sequential": round(seq_avg / avg, 2),
        })
        print(f"  {p}P-{c}C (buffer {FIXED_BUFFER}): {avg:.4f}s")

    # Experiment B
    print("\nExperiment B: buffer sizes")
    for size in BUFFER_SIZES:
        avg, std = measure(
            multithreaded_test, FIXED_PRODUCERS, FIXED_CONSUMERS, size, TOTAL_TASKS
        )
        rows.append({
            "experiment": "buffer_size",
            "version": "multithreaded",
            "producers": FIXED_PRODUCERS,
            "consumers": FIXED_CONSUMERS,
            "buffer_size": size,
            "total_tasks": TOTAL_TASKS,
            "avg_time_sec": round(avg, 6),
            "std_time_sec": round(std, 6),
            "throughput_tasks_per_sec": round(TOTAL_TASKS / avg, 2),
            "speedup_vs_sequential": round(seq_avg / avg, 2),
        })
        print(f"  buffer {size} (3P-3C): {avg:.4f}s")

    with open("results.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    print("\nDone! Results saved to results.csv")


if __name__ == "__main__":
    main()