import asyncio

async def main():
    semaphore = asyncio.Semaphore(2)

    await semaphore.acquire()
    await semaphore.acquire()

    print("Both permits acquired")

    semaphore.release()
    semaphore.release()
    semaphore.release()  # Accidental extra release

    print("Extra release did not raise an error")


asyncio.run(main())