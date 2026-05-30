import threading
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

def download(task_name, delay_seconds=None, url=None):
    if USE_REAL_HTTP:
        print(f"Starting {url}")
        response = requests.get(url, timeout=15)
        print(f"Finished {url} with status {response.status_code}")
        return

    print(f"Starting {task_name} (simulated {delay_seconds}s I/O)")
    time.sleep(delay_seconds)
    print(f"Finished {task_name}")

# ⏱ Without threading
def run_sequential():
    print("Running sequentially...")
    start = time.time()
    if USE_REAL_HTTP:
        for url in urls:
            download(task_name=url, url=url)
    else:
        for task_name, delay_seconds in tasks:
            download(task_name=task_name, delay_seconds=delay_seconds)
    end = time.time()
    print(f"Sequential took {end - start:.2f} seconds\n")

# 🚀 With threading
def run_threaded():
    print("Running with threads...")
    start = time.time()
    threads = []
    if USE_REAL_HTTP:
        for url in urls:
            t = threading.Thread(target=download, kwargs={"task_name": url, "url": url})
            threads.append(t)
            t.start()
            print("Running through threads in parallel...")
    else:
        for task_name, delay_seconds in tasks:
            t = threading.Thread(target=download, kwargs={"task_name": task_name, "delay_seconds": delay_seconds})
            threads.append(t)
            t.start()
            print("Running through threads in parallel...")

    for t in threads:
        t.join()

    end = time.time()
    print(f"Multithreaded took {end - start:.2f} seconds\n")

if not USE_REAL_HTTP:
    total = sum(delay for _, delay in tasks)
    longest = max(delay for _, delay in tasks)
    print(f"Expected: sequential ~{total}s, threaded ~{longest}s")

try:
    # Run both
    run_sequential()
    run_threaded()
except requests.RequestException as error:
    print(f"HTTP request failed: {error}")
    print("Tip: keep USE_REAL_HTTP = False for a reliable threading demo.")
