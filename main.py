#!/usr/bin/env python3
"""The Worst Pizza Topping — writes one funny line to /output/entry.txt."""
import os

ENTRY = "Try our new Wet Gym Sock pizza: one topping, still damp, still warm \u2014 the cheese is only there to apologise, and the box tastes better."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
