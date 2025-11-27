import asyncio
import aiohttp
import time

URL = "https://www.confirmoo.com/"
CONCURRENT_USERS = 5000
REQUESTS_PER_USER = 500


async def worker(session, worker_id):
    for i in range(REQUESTS_PER_USER):
        try:
            async with session.get(URL) as response:
                status = response.status
                print(f"[Worker {worker_id}] Request {i+1}: {status}")
        except Exception as e:
            print(f"[Worker {worker_id}] Error:", str(e))


async def main():
    start_time = time.time()
    async with aiohttp.ClientSession() as session:
        tasks = []
        for worker_id in range(CONCURRENT_USERS):
            tasks.append(asyncio.create_task(worker(session, worker_id)))
        await asyncio.gather(*tasks)
    end_time = time.time()
    print("\n--- TEST COMPLETE ---")
    print(f"Total time: {end_time - start_time:.2f} seconds")
    print(f"Total requests: {CONCURRENT_USERS * REQUESTS_PER_USER}")


if __name__ == "__main__":
    asyncio.run(main())
