from bounded_buffer import BoundedBuffer
from producer import Producer
from consumer import Consumer, STOP


def main():

    # 1. Create shared bounded buffer
    buffer = BoundedBuffer(capacity=5)

    # 2. Store completed tasks
    completed_tasks = []

    # 3. Create 3 consumer threads
    consumers = []

    for i in range(1, 4):
        c = Consumer(i, buffer, completed_tasks)
        consumers.append(c)

    # 4. Start consumers first
    for c in consumers:
        c.start()

    # 5. Create 3 producer threads, each producing 3 tasks
    producers = []

    for i in range(1, 4):
        p = Producer(i, buffer, 3)
        producers.append(p)

    # 6. Start producers
    for p in producers:
        p.start()

    # 7. Wait until all producers finish
    for p in producers:
        p.join()

    # 8. Send one STOP signal to each consumer
    for c in consumers:
        buffer.put(STOP)

    # 9. Wait until all consumers finish
    for c in consumers:
        c.join()

    # 10. Display final results
    expected_tasks = 3 * 3

    print("\n--- FINAL INTEGRATION TEST ---")
    print("Expected tasks:", expected_tasks)
    print("Completed tasks:", len(completed_tasks))
    print("Remaining buffer size:", buffer.size())

    if len(completed_tasks) == expected_tasks and buffer.size() == 0:
        print("INTEGRATION TEST PASSED!")
    else:
        print("INTEGRATION TEST FAILED!")


if __name__ == "__main__":
    main()