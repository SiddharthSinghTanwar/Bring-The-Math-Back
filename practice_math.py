#!/usr/bin/env python3
"""Interactive practice for squares, cubes and multiplication tables.

Usage: run the script and follow prompts. Type 'stop' at any prompt to end early.
"""
import sys
import random


def get_mode():
    while True:
        choice = input("Practice (squares/cubes/tables): ").strip().lower()
        if choice in ("squares", "square", "s"):
            return "squares"
        if choice in ("cubes", "cube", "c"):
            return "cubes"
        if choice in ("tables", "table", "t"):
            return "tables"
        print("Please enter 'squares', 'cubes', or 'tables'.")


def get_range():
    while True:
        s = input("Enter range (start end) or single max (e.g. 2 10 or 10): ").strip()
        if s.lower() == "stop":
            return None
        parts = s.split()
        try:
            if len(parts) == 1:
                start = 1
                end = int(parts[0])
            else:
                start = int(parts[0])
                end = int(parts[1])
            if start > end:
                start, end = end, start
            return start, end
        except ValueError:
            print("Invalid input. Please enter one or two integers.")


def ask_numeric(prompt):
    ans = input(prompt).strip()
    if ans.lower() == "stop":
        return "stop"
    try:
        # allow integer answers only for this practice script
        return int(ans)
    except ValueError:
        return None


def run_squares(start, end):
    asked = 0
    correct = 0
    print(f"Asking random squares between {start} and {end}. Type 'stop' to finish.")
    while True:
        n = random.randint(start, end)
        resp = ask_numeric(f"{n}^2 = ")
        if resp == "stop":
            break
        if resp is None:
            print("Please enter a number or 'stop'.")
            resp = ask_numeric(f"{n}^2 = ")
            if resp == "stop":
                break
            if resp is None:
                print("Skipped as invalid.")
                asked += 1
                print(f"Incorrect. Answer: {n*n}")
                continue
        asked += 1
        if resp == n * n:
            print("Correct!")
            correct += 1
        else:
            print(f"Incorrect. Answer: {n*n}")
    return asked, correct


def run_cubes(start, end):
    asked = 0
    correct = 0
    print(f"Asking random cubes between {start} and {end}. Type 'stop' to finish.")
    while True:
        n = random.randint(start, end)
        resp = ask_numeric(f"{n}^3 = ")
        if resp == "stop":
            break
        if resp is None:
            print("Please enter a number or 'stop'.")
            resp = ask_numeric(f"{n}^3 = ")
            if resp == "stop":
                break
            if resp is None:
                print("Skipped as invalid.")
                asked += 1
                print(f"Incorrect. Answer: {n**3}")
                continue
        asked += 1
        if resp == n ** 3:
            print("Correct!")
            correct += 1
        else:
            print(f"Incorrect. Answer: {n**3}")
    return asked, correct


def run_tables(start, end, upto=10):
    asked = 0
    correct = 0
    print(f"Asking random tables for numbers between {start} and {end}. Type 'stop' to finish.")
    while True:
        n = random.randint(start, end)
        k = random.randint(1, upto)
        resp = ask_numeric(f"{n} x {k} = ")
        if resp == "stop":
            break
        if resp is None:
            print("Please enter a number or 'stop'.")
            resp = ask_numeric(f"{n} x {k} = ")
            if resp == "stop":
                break
            if resp is None:
                print("Skipped as invalid.")
                asked += 1
                print(f"Incorrect. Answer: {n*k}")
                continue
        asked += 1
        if resp == n * k:
            print("Correct!")
            correct += 1
        else:
            print(f"Incorrect. Answer: {n*k}")
    return asked, correct


def main():
    print("Practice Squares, Cubes or Tables. Type 'stop' to end anytime.")
    mode = get_mode()
    rng = get_range()
    if rng is None:
        print("No range provided. Exiting.")
        return
    start, end = rng

    total_asked = 0
    total_correct = 0
    if mode == "squares":
        asked, correct = run_squares(start, end)
        total_asked += asked
        total_correct += correct
    elif mode == "cubes":
        asked, correct = run_cubes(start, end)
        total_asked += asked
        total_correct += correct
    else:
        # tables
        asked, correct = run_tables(start, end)
        total_asked += asked
        total_correct += correct

    print("\nSession ended.")
    print(f"You answered {total_correct} out of {total_asked} correctly.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nInterrupted. Bye.")
        sys.exit(0)
