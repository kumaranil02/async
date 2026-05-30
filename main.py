import asyncio
import time

async def async_sleep():
    print("Sleeping for 2 seconds...")
    await asyncio.sleep(2)
    print("Done sleeping!")

async def print_hello():
    print("Hello, World!")

async def return_hello():
     print("Hello, Again!!")
    #  return "Hello, World!"

async def main():
    start_time = time.time()
    # task = asyncio.create_task(async_sleep())
    # await async_sleep()
    # await task
    # await print_hello()
    # result = await return_hello()
    # print(f"Result from return_hello: {result}")

    await asyncio.gather(async_sleep(), print_hello(), return_hello()) ## Gathers multiple coroutines and runs them concurrently

    print(f"Total time taken: {time.time() - start_time:.2f} seconds")

if __name__ == "__main__":
    asyncio.run(main())


