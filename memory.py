"""
Threads share memory automatically.

Best for:
•	Shared counters
•	Shared caches
•	Shared application state


This Python script demonstrates how to manage shared data in a multi-threaded environment. It uses five concurrent threads to increment a global counter safely.

Explanation:

* Shared Resource: Multiple threads modify the same counter variable simultaneously.
* Race Condition: Without protection, concurrent access would cause data corruption.
* Threading Lock: A threading.Lock() acts as a safety gate for the resource.
* Critical Section: The with lock: block ensures only one thread updates the counter at a time.
* Thread Synchronization: The join() method forces the main program to wait until all workers finish.

To explore this multi-threading concept further, I can help you with a few next steps. Let me know if you would like to:

* See what happens to the final value if you remove the lock
* Rewrite this exact logic using multiprocessing instead of threads
* Compare the performance using Python's concurrent.futures module




"""

import threading

counter = 0


def increment_worker(lock, worker_id):
    global counter

    for _ in range(100000):

        # Critical section
        with lock:
            counter += 1

    print(f"Worker {worker_id} finished")


if __name__ == "__main__":
    lock = threading.Lock()

    threads = [
        threading.Thread(target=increment_worker, args=(lock, i)) for i in range(5)
    ]

    for t in threads:
        t.start()

    for t in threads:
        t.join()

    print(f"\nFinal counter value = {counter}")
