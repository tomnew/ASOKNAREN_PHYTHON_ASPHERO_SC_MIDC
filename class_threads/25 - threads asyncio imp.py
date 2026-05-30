import asyncio
import requests
import time

# Default mode uses local sleep to avoid flaky external services (e.g., 503 from httpbin).
USE_REAL_HTTP = False

# Each task has a label and expected I/O wait time (seconds).
tasks = [
    ("Task-A", 2),
    ("Task-B", 5),
    ("Task-C", 3),
    ("Task-D", 4),
    ("Task-E", 6),
]

# Optional real URLs if you want real network calls.
urls = [
    "https://httpbin.org/delay/2",
    "https://httpbin.org/delay/5",
    "https://httpbin.org/delay/3",
    "https://httpbin.org/delay/4",
    "https://httpbin.org/delay/6",
]

async def download(task_name, delay_seconds=None, url=None):
    if USE_REAL_HTTP:
        print(f"Starting {url}")
        # Use a thread for blocking requests so the asyncio event loop stays responsive.
        response = await asyncio.to_thread(requests.get, url, timeout=15)
        print(f"Finished {url} with status {response.status_code}")
        return

    print(f"Starting {task_name} (simulated {delay_seconds}s I/O)")
    await asyncio.sleep(delay_seconds)
    print(f"Finished {task_name}")

# ⏱ Without concurrency
async def run_sequential():
    print("Running sequentially...")
    start = time.time()
    if USE_REAL_HTTP:
        for url in urls:
            await download(task_name=url, url=url)
    else:
        for task_name, delay_seconds in tasks:
            await download(task_name=task_name, delay_seconds=delay_seconds)
    end = time.time()
    print(f"Sequential took {end - start:.2f} seconds\n")

# 🚀 With asyncio concurrency
async def run_concurrent():
    print("Running with asyncio concurrency...")
    start = time.time()
    if USE_REAL_HTTP:
        coroutines = [download(task_name=url, url=url) for url in urls]
    else:
        coroutines = [
            download(task_name=task_name, delay_seconds=delay_seconds)
            for task_name, delay_seconds in tasks
        ]

    await asyncio.gather(*coroutines)

    end = time.time()
    print(f"Async concurrent took {end - start:.2f} seconds\n")

if not USE_REAL_HTTP:
    total = sum(delay for _, delay in tasks)
    longest = max(delay for _, delay in tasks)
    print(f"Expected: sequential ~{total}s, concurrent ~{longest}s")

async def main():
    try:
        # Run both
        await run_sequential()
        await run_concurrent()
    except requests.RequestException as error:
        print(f"HTTP request failed: {error}")
        print("Tip: keep USE_REAL_HTTP = False for a reliable asyncio demo.")


if __name__ == "__main__":
    asyncio.run(main())
