
import threading
import time

from bounded_buffer import BoundedBuffer


# Test 1: Normal insertion and removal
def test_basic_operations():

    print("\n--- TEST 1: Basic Operations ---")

    buffer = BoundedBuffer(capacity=2)

    buffer.put("Task-1")
    buffer.put("Task-2")

    print("Current size:", buffer.size())

    task1 = buffer.get()
    task2 = buffer.get()

    assert task1 == "Task-1"
    assert task2 == "Task-2"
    assert buffer.size() == 0

    print("TEST 1 PASSED!")


# Test 2: Producer waits when buffer is full
def test_buffer_full():

    print("\n--- TEST 2: Buffer Full ---")

    buffer = BoundedBuffer(capacity=1)

    buffer.put("Task-1")

    producer_finished = threading.Event()

    def extra_producer():
        buffer.put("Task-2")
        producer_finished.set()

    thread = threading.Thread(target=extra_producer)

    thread.start()

    time.sleep(0.5)

    assert not producer_finished.is_set()

    print("Producer is waiting because buffer is full.")

    buffer.get()

    thread.join(timeout=2)

    assert producer_finished.is_set()

    print("TEST 2 PASSED!")


# Test 3: Consumer waits when buffer is empty
def test_buffer_empty():

    print("\n--- TEST 3: Buffer Empty ---")

    buffer = BoundedBuffer(capacity=2)

    consumer_result = []

    def extra_consumer():
        task = buffer.get()
        consumer_result.append(task)

    thread = threading.Thread(target=extra_consumer)

    thread.start()

    time.sleep(0.5)

    assert thread.is_alive()

    print("Consumer is waiting because buffer is empty.")

    buffer.put("Task-3")

    thread.join(timeout=2)

    assert not thread.is_alive()
    assert consumer_result == ["Task-3"]

    print("TEST 3 PASSED!")


# Run all tests
if __name__ == "__main__":

    test_basic_operations()
    test_buffer_full()
    test_buffer_empty()

    print("\nALL BUFFER TESTS PASSED!")
