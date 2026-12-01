import asyncio
import random

#Example: e-commerce request processor 
# Producer: Simulate an API receiving client requests
async def receive_requests(queue: asyncio.Queue, request_total: int):
    for request_id in range(1, request_total + 1):
        # Simulate time variable between user purchases
        await asyncio.sleep(random.uniform(0.1, 0.4))

        request = {"id": request_id, "client": f"User_{request_id}"}

        # Put request on queue (if queue is full, wait here without freezing the program)
        await queue.put(request)
        print(f"[API] Request #{request_id} received and put on queue. (On hold: {queue.qsize})")

# Consumer: Simulate a background worker processing the request
async def process_requests(worker_name: str, queue: asyncio.Queue):
    while True:
    # Wait till the request is available on queue
        request = await queue.get()
        try:
            print(f"[worker_name] Processing payment and sending email to Request #{request['id']}...")
            # Simulate a slow net task
            await asyncio.sleep(random.uniform(0.8, 1.5))
        except Exception as e:
            print(f"[{worker_name}] Error on Request #{request['id']}: {e}")
        finally:
            # MANDATORY: Notify the queue that this item finished processing.
            queue.task_done()

async def main():
    requests_queue = asyncio.Queue(maxsize=5)
    #1. Run 3 workers in the background
    workers = [
        asyncio.create_task(process_requests(f"Worker-{i}", requests_queue))
        for i in range(1, 4)
    ]

    # 2. Simulate the arrival of 10 requests and wait for them to enter the queue.
    await receive_requests(requests_queue, request_total=10)

    # 3. Wait until the queue is empty 
    await requests_queue.join()
    print("\n All requests processed successfully.")

    # 4. Cancel all workers because they all have infinite loop (while True)
    for w in workers:
        w.cancel()

if __name__ == '__main__':
    asyncio.run(main())