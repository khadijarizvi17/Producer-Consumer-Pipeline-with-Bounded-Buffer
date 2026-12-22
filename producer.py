import time
import threading

class Producer(threading.Thread):

    def __init__(self, producer_id, buffer, number_of_tasks):
        super().__init__()

        self.producer_id = producer_id
        self.buffer = buffer
        self.number_of_tasks = number_of_tasks

    def run(self):
        print(f"Producer {self.producer_id} started")

        for i in range(1, self.number_of_tasks + 1):

            task = f"Task-{self.producer_id}-{i}"

            self.buffer.put(task)
          
            print(f"Producer {self.producer_id} produced: {task}")
            
            time.sleep(0.5)
        print(f"Producer {self.producer_id} finished")