import asyncio

async def async_sleep(duration):
    print("Sleeping...")
    await asyncio.sleep(duration)
    print("Awake!")
    return duration

async def main():
    pending = set()
    for i in range(1,11):
        pending.add(asyncio.create_task(async_sleep(i)))

    add_task = True

    while len(pending) > 0:
        # we can add timeout to wait for tasks to complete, or specify 
        # return_when to return when the first task is completed
        done, pending = await asyncio.wait(pending, timeout=2)#return_when=asyncio.FIRST_COMPLETED)
        for task in done:
            print(await task)
            print(f"Task completed with result: {task.result()}")
        
        if add_task:
            new_task = asyncio.create_task(async_sleep(1))
            pending.add(new_task)
            print("Added a new task.")
            add_task = False

if __name__ == "__main__":
    asyncio.run(main())