"""
threading.Queue

Best for:
•	Producer/consumer systems
•	Task queues
•	Background workers


This Python script demonstrates an advanced Producer-Consumer pattern using multiple producer threads and a single consumer thread.
It relies on a thread-safe queue to pass data and synchronize work seamlessly.

Explanation:

Thread-Safe Queue: The queue.Queue() automatically handles internal locking so multiple threads can safely push and pull data.

Output Synchronization: A threading.Lock() ensures that console print statements from different threads do not overlap or corrupt output.

Queue Blocking: The task_queue.get() method automatically pauses the consumer thread if the queue is empty.

Task Completion Tracking: The task_queue.task_done() call alerts the queue that an item has been fully processed.

Queue Joining: The task_queue.join() blocks the main program until all items pushed to the queue are processed.


"""

import threading
import queue
import random
import time


def producer(task_queue, lock, worker_id):
    for i in range(5):
        number = random.randint(1, 100)

        task_queue.put((worker_id, number))

        with lock:
            print(f"[Producer {worker_id}] produced {number}")

        time.sleep(0.5)


def consumer(task_queue, lock):
    total = 0

    for _ in range(15):
        worker_id, number = task_queue.get()

        total += number

        with lock:
            print(f"[Consumer] got {number} from worker {worker_id}")

        task_queue.task_done()

    with lock:
        print(f"\nFinal total = {total}")


if __name__ == "__main__":
    task_queue = queue.Queue()
    lock = threading.Lock()

    producers = [
        threading.Thread(target=producer, args=(task_queue, lock, i)) for i in range(3)
    ]

    consumer_thread = threading.Thread(target=consumer, args=(task_queue, lock))

    for p in producers:
        p.start()

    consumer_thread.start()

    for p in producers:
        p.join()

    task_queue.join()

    consumer_thread.join()
