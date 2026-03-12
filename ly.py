import time
import sys
from colorama import init, Fore, Style

init(autoreset=True)

def type_lyric(line, char_delay=0.03, color=Fore.CYAN):
    """Prints each lyric with a typing effect and color."""
    for char in line:
        print(color + char, end='', flush=True)
        time.sleep(char_delay)
    print(Style.RESET_ALL)

def print_lyrics():
    lyrics = [
        "Mein ab kyun hosh may aata nahi?",
        "Sukoon yeh dil kyun paata nahi?",
        "Kyun torrun khud se jo thay waaday?",
        "Ke ab yeh ishq nibhaana nahi?",
        "Mein morrun tum se jo yeh chehra",
        "Dobara nazar milana nahi",
        "Yeh duniya jaanay mera dard",
        "Tujhe yeh nazar kyun aata nahi?",
    ]

    # Tuned delays for smoother timing with song feel
    delays = [1.2, 1.1, 1.3, 1.5, 1.2, 1.4, 1.2, 1.5]

    print(Fore.MAGENTA + "One last message to you ❤:\n")
    time.sleep(1.0)

    for i, line in enumerate(lyrics):
        type_lyric(line)
        time.sleep(delays[i])

print_lyrics()
time.sleep(0.02) 