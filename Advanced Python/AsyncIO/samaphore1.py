import asyncio

semaphore = asyncio.Semaphore(3)

async def cook(order_id):
    async with semaphore:
        print(f"Order {order_id} started")

        await asyncio.sleep(2)

        print(f"Order {order_id} finished")


async def main():
    await asyncio.gather(
        cook(order_id=1),
        cook(order_id=2),
        cook(order_id=3),
        cook(order_id=4),
        cook(order_id=5),
        cook(order_id=6),
        cook(order_id=7),
        cook(order_id=8),
    )


asyncio.run(main())