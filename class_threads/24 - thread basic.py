import threading
import time

def worker():
    print("Doing work...wait for 5 seconds.")

    # Simulate some work with a sleep
    time.sleep(5)  # Simulates a long task, # long-running tasks without freezing the UI.
    print("Work done!")
    # This is a simple worker function that simulates doing some work.
    # It prints a message, sleeps for 2 seconds to simulate work, and then prints another message.
    # In a real application, this function could perform any long-running task.

# Create the thread
t = threading.Thread(target=worker)

# Start it
t.start()

# Wait for it to finish (optional)
t.join()

print("Main thread continues...")


# This code snippet demonstrates the creation and management of threads in Python.
# It defines a simple worker function that prints a message. A thread is created to run
# this function, and it is started. The main thread waits for the worker thread to finish
# using `join()`. This is a basic example of how to use threading in Python to perform