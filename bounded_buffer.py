
import threading
from collections import deque

# Set to False during benchmarking so printing does not slow down timing
VERBOSE = True


class BoundedBuffer:

    def __init__(self, capacity):

        if capacity <= 0:
            raise ValueError("Capacity must be positive")

        self.capacity = capacity
        self.buffer = deque()

        # Create a Lock
        self.lock = threading.Lock()

        # Create Condition Variable using the Lock
        self.condition = threading.Condition(self.lock)

    # Producer calls this method
    def put(self, task):

        with self.condition:

            # Wait while buffer is full
            while len(self.buffer) >= self.capacity:

                if VERBOSE:
                    print("Buffer FULL! Producer waiting...")

                self.condition.wait()

            # Add task to buffer
            self.buffer.append(task)

            if VERBOSE:
                print("Produced:", task)

            # Notify waiting threads
            self.condition.notify_all()

    # Consumer calls this method
    def get(self):

        with self.condition:

            # Wait while buffer is empty
            while len(self.buffer) == 0:

                if VERBOSE:
                    print("Buffer EMPTY! Consumer waiting...")

                self.condition.wait()

            # Remove task from buffer
            task = self.buffer.popleft()

            if VERBOSE:
                print("Consumed:", task)

            # Notify waiting threads
            self.condition.notify_all()

            return task

    # Return current buffer size
    def size(self):

        with self.condition:
            return len(self.buffer)
        