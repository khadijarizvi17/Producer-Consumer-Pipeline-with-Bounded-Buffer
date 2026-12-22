from consumer import Consumer
from bounded_buffer import BoundedBuffer

# Maryam's bounded buffer
buffer = BoundedBuffer(capacity=5)

completed_tasks = []

# Create 3 consumers
consumers = [
    Consumer(i + 1, buffer, completed_tasks)
    for i in range(3)
]

# Start consumers first
for consumer in consumers:
    consumer.start()

# Add tasks to buffer
tasks = [f"Task {i}" for i in range(1, 7)]

for task in tasks:
    buffer.put(task)

# Send one None signal to each consumer
for _ in consumers:
    buffer.put(None)

# Wait for all consumers to finish
for consumer in consumers:
    consumer.join()

print("\nAll consumers finished!")
print("Total processed:", len(completed_tasks))
print("Completed tasks:", completed_tasks)

# Verify results
assert len(completed_tasks) == len(tasks)
assert sorted(completed_tasks) == sorted(tasks)

print("TEST PASSED!")