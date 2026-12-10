import threading
import time

reception = threading.Semaphore(5)

def enter_room(patient):
    print(f"Patient {patient} is waiting")
    reception.acquire()
    print(f"Patient {patient} entered the room")
    time.sleep(2)
    print(f"Patient {patient} left the room")
    reception.release()


patients = []

for i in range(10):
    patient = threading.Thread(target=enter_room, args=(i,))
    patients.append(patient)
    patient.start()