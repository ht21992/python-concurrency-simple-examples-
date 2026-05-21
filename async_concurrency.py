"""

Async Concurrency ( asyncio)
This is cooperative concurrency.
Best for:
•	APIs
•	Networking
•	Chat systems
•	Web scraping
•	Thousands of connection


This Python script demonstrates how to manage shared data in an asynchronous environment. It uses five concurrent tasks to update a global counter using Python's asyncio framework.

Explanation:

Asynchronous Concurrency: Multiple cooperative tasks modify the same shared_counter variable.

Async Lock: An asyncio.Lock() acts as a safety gate during context switches.

Critical Section: The async with lock: block ensures only one task modifies the counter at a time.

Non-Blocking Sleep: The await asyncio.sleep() pauses a task without freezing the entire program.

Task Gathering: The asyncio.gather() function runs all tasks concurrently and waits for them to finish.

"""

import asyncio
import random

shared_counter = 0
lock = asyncio.Lock()


async def worker(worker_id):
    global shared_counter

    for _ in range(100):

        async with lock:
            shared_counter += 1
        print(f"Worker {worker_id} change shared_counter to {shared_counter} ")
        await asyncio.sleep(random.uniform(0.001, 0.01))

    print(f"Worker {worker_id} finished")


async def main():

    tasks = [asyncio.create_task(worker(i)) for i in range(5)]

    await asyncio.gather(*tasks)

    print(f"\nFinal counter = {shared_counter}")


asyncio.run(main())
