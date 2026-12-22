import threading
from bounded_buffer import BoundedBuffer
from producer_integrated import Producer

NUMBER_OF_PRODUCERS = 3
NUMBER_OF_CONSUMERS = 3
TASKS_PER_PRODUCER = 3
BUFFER_CAPACITY = 5
STOP = "STOP"

shared_buffer = BoundedBuffer(capacity=BUFFER_CAPACITY)
consumed_tasks = []
consumed_lock = threading.Lock()


def consumer(consumer_id):
    print(f"Consumer {consumer_id} started")
    while True:
        task = shared_buffer.get()
        if task == STOP:
            print(f"Consumer {consumer_id} stopping")
            break
        with consumed_lock:
            consumed_tasks.append(task)
        print(f"Consumer {consumer_id} processed: {task}")


# Start consumers first so producers never get stuck on a full buffer.
consumer_threads = []
for consumer_id in range(1, NUMBER_OF_CONSUMERS + 1):
    thread = threading.Thread(target=consumer, args=(consumer_id,))
    thread.start()
    consumer_threads.append(thread)

# Start the three producer threads, all using the SAME bounded buffer.
producers = [
    Producer(i, shared_buffer, TASKS_PER_PRODUCER)
    for i in range(1, NUMBER_OF_PRODUCERS + 1)
]

for producer_thread in producers:
    producer_thread.start()

for producer_thread in producers:
    producer_thread.join()

# Send one stop signal to each consumer after all producers finish.
for _ in range(NUMBER_OF_CONSUMERS):
    shared_buffer.put(STOP)

for consumer_thread in consumer_threads:
    consumer_thread.join()

expected_tasks = NUMBER_OF_PRODUCERS * TASKS_PER_PRODUCER
print("\n--- INTEGRATION TEST RESULT ---")
print("Expected tasks:", expected_tasks)
print("Consumed tasks:", len(consumed_tasks))
print("Remaining buffer size:", shared_buffer.size())

if len(consumed_tasks) == expected_tasks and shared_buffer.size() == 0:
    print("INTEGRATION TEST PASSED")
else:
    print("INTEGRATION TEST FAILED")
