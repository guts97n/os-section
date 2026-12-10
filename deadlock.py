import threading
import time

resource_1 = threading.Lock()
resource_2 = threading.Lock()

def thread_one():
    with resource_1:
        print("Thread 1 acquired resource 1")
        time.sleep(1)
        print("Thread 1 waiting for resource 2")
        with resource_2:
            print("Thread 1 acquired resource 2")

def thread_two():
    with resource_2:
        print("Thread 2 acquired resource 2")
        time.sleep(1)
        print("Thread 2 waiting for resource 1")
        with resource_1:
            print("Thread 2 acquired resource 1")


a = threading.Thread(target=thread_one)
b = threading.Thread(target=thread_two)

a.start()
b.start()