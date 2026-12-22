import queue
from producer import Producer

# Temporary shared queue
shared_buffer = queue.Queue()

# Create 3 producers
p1 = Producer(1, shared_buffer, 3)
p2 = Producer(2, shared_buffer, 3)
p3 = Producer(3, shared_buffer, 3)

# Start producers
p1.start()
p2.start()
p3.start()

# Wait for completion
p1.join()
p2.join()
p3.join()

print("\nAll producers have finished.")

# Count tasks first
total_tasks = shared_buffer.qsize()

print("\nTotal tasks generated:", total_tasks)

if total_tasks == 9:
    print("TEST PASSED: All tasks generated successfully!")
else:
    print("TEST FAILED")

# Display tasks without removing them
print("\nTasks in shared buffer:")

for task in list(shared_buffer.queue):
    print(task)