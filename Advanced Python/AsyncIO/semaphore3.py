import asyncio

async def main():
    semaphore = asyncio.BoundedSemaphore(2)

    await semaphore.acquire()
    await semaphore.acquire()

    semaphore.release()
    semaphore.release()

    print("Both permits returned")

    semaphore.release()  # Raises ValueError


asyncio.run(main())