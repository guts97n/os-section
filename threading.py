import threading
import time

def thread_one():
    print("Thread started", threading.current_thread().name)
    time.sleep(2)
    print("Thread ended", threading.current_thread().name)

def thread_two():
    print("Thread started", threading.current_thread().name)
    print("Thread ended", threading.current_thread().name)


a = threading.Thread(target=thread_one, name="Thread 1")
b = threading.Thread(target=thread_two, name="Thread 2")

a.start()
b.start()