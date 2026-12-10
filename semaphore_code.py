import threading
import time

# ---------- Example 1: Examination room (semaphore with limit of 1) ----------
examinationroom = threading.Semaphore(1)  # only one patient at a time


def enter_examinationroom(num):
    print(f"Patient {num} is waiting for their turn.\n")
    examinationroom.acquire()  # Acquire the semaphore
    print(f"Patient {num} is in the examination room.\n")
    time.sleep(2)  # Simulate the time spent in the examination room
    print(f"Patient {num} has left the examination room.\n")
    examinationroom.release()  # Release the semaphore


patients = []

for i in range(10):
    patient_thread = threading.Thread(target=enter_examinationroom, args=(i,))
    patients.append(patient_thread)
    patient_thread.start()

for patient_thread in patients:
    patient_thread.join()

print("All patients have been examined.\n")


# ---------- Example 2: Playroom (counting semaphore with limit of 5) ----------
playroom = threading.Semaphore(5)  # up to 5 players at the same time


def enter_player(num):
    print(f"Player {num} is waiting for playroom\n")
    playroom.acquire()

    print(f"Player {num} acquired playroom\n")
    time.sleep(4)
    print(f"Player {num} has left playroom\n")

    playroom.release()


players = []

for i in range(1, 16):
    player_thread = threading.Thread(target=enter_player, args=(i,))
    players.append(player_thread)
    player_thread.start()

for x in players:
    x.join()

print("All players are done.")
