import asyncio

semaphore = asyncio.Semaphore(1)

async def work(task_id):
    try:
        await asyncio.wait_for(
            semaphore.acquire(),
            timeout=2
        )
    except TimeoutError:
        print(f"Task {task_id} timed out waiting")
        return

    try:
        print(f"Task {task_id} entered")
        await asyncio.sleep(5)
    finally:
        semaphore.release()

async def main():
    await asyncio.gather(
        work(1),
        work(2)
    )

asyncio.run(main())