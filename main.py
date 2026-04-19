import time
import queue
import threading

class RetryQueue:
    def __init__(self):
        self.queue = queue.Queue()

    def put(self, item):
        self.queue.put(item)

    def get(self):
        return self.queue.get()

    def task(self, item):
        try:
            print(f"Processing {item}")
            time.sleep(1)
            print(f"Processed {item}")
        except Exception as e:
            print(f"Error processing {item}: {e}")
            self.put(item)

    def worker(self):
        while True:
            item = self.get()
            self.task(item)
            self.queue.task_done()

    def start(self, num_workers):
        for _ in range(num_workers):
            threading.Thread(target=self.worker, daemon=True).start()

    def delay_retry(self, item, delay):
        def delayed_task():
            time.sleep(delay)
            self.put(item)
        threading.Thread(target=delayed_task, daemon=True).start()

    def add_item(self, item, retry_delay=5):
        self.put(item)
        self.delay_retry(item, retry_delay)

retry_queue = RetryQueue()
retry_queue.start(5)

for i in range(10):
    retry_queue.add_item(i)

while True:
    time.sleep(1)