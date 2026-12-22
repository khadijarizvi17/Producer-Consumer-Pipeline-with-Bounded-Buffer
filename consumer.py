
import threading
import time

# Special signal to stop consumers
STOP = None


class Consumer(threading.Thread):

    def __init__(self, consumer_id, buffer, completed_tasks):
        super().__init__()

        self.consumer_id = consumer_id
        self.buffer = buffer
        self.completed_tasks = completed_tasks

    def process_task(self, task):
        """Process the retrieved task."""

        print(f"Consumer {self.consumer_id} is processing: {task}")

        # Simulate processing time
        time.sleep(1)

        self.completed_tasks.append(task)

        print(f"Consumer {self.consumer_id} completed: {task}")

    def run(self):

        print(f"Consumer {self.consumer_id} started.")

        while True:

            # Retrieve task from shared bounded buffer
            task = self.buffer.get()

            # Check whether all tasks are finished
            if task is STOP:
                print(f"Consumer {self.consumer_id} stopped.")
                break

            # Process the retrieved task
            self.process_task(task)
