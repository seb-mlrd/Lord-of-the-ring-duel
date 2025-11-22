import time

def typeWriter(text: str):
    for value in text:
        print(value, flush=True, end="")
        time.sleep(0.05)
    print()
        