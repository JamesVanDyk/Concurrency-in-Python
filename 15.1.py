#James Van Dyk
#15.1.py

import multiprocessing
import time
import random
import os

def the_time():
        wait = random.randint(1, 5)
        time.sleep(wait)
        print(f"After {wait} seconds, the time is {time.ctime()}, from process id {os.getpid()}")

if __name__ == "__main__":
    # Create and start the processes
    for i in range(3):
        p = multiprocessing.Process(target=the_time)
        p.start()