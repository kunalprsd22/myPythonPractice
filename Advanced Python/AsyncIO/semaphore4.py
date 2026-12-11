import asyncio

semaphore = asyncio.Semaphore(2)

async def process_task(task_id):
    async with semaphore:
        print(f"Task {task_id} started")

        await asyncio.sleep(1)

        if task_id == 2:
            raise ValueError("Task 2 failed")

        return f"Task {task_id} succeeded"


async def main():
    results = await asyncio.gather(
        *(process_task(i) for i in range(1, 5)),
        return_exceptions=True
    )

    for result in results:
        print(result)


asyncio.run(main())