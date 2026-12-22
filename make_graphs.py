import csv
import os

import matplotlib
matplotlib.use("Agg")  # saves images without needing a window
import matplotlib.pyplot as plt

OUTPUT_DIR = "graphs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ---------- Load results.csv ----------
rows = []
with open("results.csv", newline="") as f:
    for r in csv.DictReader(f):
        rows.append({
            "experiment": r["experiment"],
            "producers": int(r["producers"]),
            "consumers": int(r["consumers"]),
            "buffer_size": int(r["buffer_size"]),
            "time": float(r["avg_time_sec"]),
            "std": float(r["std_time_sec"]),
            "throughput": float(r["throughput_tasks_per_sec"]),
            "speedup": float(r["speedup_vs_sequential"]),
        })

baseline = [r for r in rows if r["experiment"] == "baseline"][0]
combos = [r for r in rows if r["experiment"] == "combinations"]
buffers = [r for r in rows if r["experiment"] == "buffer_size"]


def add_labels(ax, bars, fmt):
    for bar in bars:
        ax.annotate(
            fmt.format(bar.get_height()),
            (bar.get_x() + bar.get_width() / 2, bar.get_height()),
            ha="center", va="bottom", fontsize=9,
            xytext=(0, 3), textcoords="offset points",
        )


# ---------- Graph 1: Sequential vs Multithreaded (3P-3C, buffer 10) ----------
best = [r for r in combos if r["producers"] == 3 and r["consumers"] == 3][0]

fig, ax = plt.subplots(figsize=(6, 5))
bars = ax.bar(
    ["Sequential", "Multithreaded\n(3P-3C)"],
    [baseline["time"], best["time"]],
    yerr=[baseline["std"], best["std"]],
    capsize=5, color=["#d9534f", "#5cb85c"],
)
add_labels(ax, bars, "{:.3f} s")
ax.set_ylabel("Execution Time (seconds)")
ax.set_title("Sequential vs Multithreaded Execution Time")
fig.tight_layout()
fig.savefig(f"{OUTPUT_DIR}/graph1_sequential_vs_multithreaded.png", dpi=150)
plt.close(fig)

# ---------- Graph 2: Throughput for each producer/consumer combination ----------
labels = [f"{r['producers']}P-{r['consumers']}C" for r in combos]

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(labels, [r["throughput"] for r in combos], color="#428bca")
ax.axhline(baseline["throughput"], color="#d9534f", linestyle="--",
           label=f"Sequential ({baseline['throughput']:.0f} tasks/s)")
add_labels(ax, bars, "{:.0f}")
ax.set_xlabel("Producer-Consumer Combination")
ax.set_ylabel("Throughput (tasks/second)")
ax.set_title("Throughput for Different Producer/Consumer Combinations")
ax.legend()
fig.tight_layout()
fig.savefig(f"{OUTPUT_DIR}/graph2_throughput_combinations.png", dpi=150)
plt.close(fig)

# ---------- Graph 3: Speedup for each combination ----------
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(labels, [r["speedup"] for r in combos], color="#5bc0de")
ax.axhline(1.0, color="#d9534f", linestyle="--", label="Sequential (1.0x)")
add_labels(ax, bars, "{:.2f}x")
ax.set_xlabel("Producer-Consumer Combination")
ax.set_ylabel("Speedup vs Sequential")
ax.set_title("Speedup for Different Producer/Consumer Combinations")
ax.legend()
fig.tight_layout()
fig.savefig(f"{OUTPUT_DIR}/graph3_speedup_combinations.png", dpi=150)
plt.close(fig)

# ---------- Graph 4: Effect of buffer size (3P-3C) ----------
sizes = [r["buffer_size"] for r in buffers]
times = [r["time"] for r in buffers]
stds = [r["std"] for r in buffers]

fig, ax = plt.subplots(figsize=(7, 5))
ax.errorbar(sizes, times, yerr=stds, marker="o", capsize=5, color="#f0ad4e")
for s, t in zip(sizes, times):
    ax.annotate(f"{t:.3f}", (s, t), ha="center", va="bottom", fontsize=9,
                xytext=(0, 6), textcoords="offset points")
ax.set_xscale("log")
ax.set_xticks(sizes)
ax.set_xticklabels([str(s) for s in sizes])
ax.set_ylim(0, max(times) * 1.4)  # start at 0 so differences are not exaggerated
ax.set_xlabel("Buffer Size")
ax.set_ylabel("Execution Time (seconds)")
ax.set_title("Effect of Buffer Size on Execution Time (3P-3C)")
fig.tight_layout()
fig.savefig(f"{OUTPUT_DIR}/graph4_buffer_size_effect.png", dpi=150)
plt.close(fig)

print("Done! 4 graphs saved in the 'graphs' folder:")
for name in sorted(os.listdir(OUTPUT_DIR)):
    print("  -", name)