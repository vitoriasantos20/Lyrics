import time
from threading import Thread, Lock
import sys

lock = Lock()

def animate_text(text, delay=0.1):
    with lock:
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(delay)
        print()

def sing_lyric(lyric, delay, speed):
    time.sleep(delay)
    animate_text(lyric, speed)

def sing_song():
    lyrics = [
        ("\n""I just wanna see how beautiful you are", 0.15),
        ("You know that I see it", 0.14),
        ("I know you're a star", 0.10),
        ("Where you go, I'll follow", 0.10),
        ("No matter how far", 0.11),
        ("If life is a movie", 0.10),
        ("Oh, you're the best part, oh", 0.22),
        ("You're the best part, oh", 0.19),
        ("Best part...", 0.16),
        
    ]
    delays = [0.3, 5.9, 8.9, 13.6, 15.3, 19.8, 23.9, 27.2, 30.6]

    threads = []
    for i in range(len(lyrics)):
        lyric, speed = lyrics[i]
        t = Thread(target=sing_lyric, args=(lyric, delays[i], speed))
        threads.append(t)
        t.start()

    for thread in threads:
        thread.join()

if __name__ == "__main__":
    sing_song()