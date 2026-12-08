# Keep asking until the marks are valid
while True:
    raw = input("Marks out of 100: ").strip()
    if not raw.isdigit():
        print("Try again: a whole number from 0 to 100.")
        continue

    marks = int(raw)
    if not (0 <= marks <= 100):
        print("Try again: a whole number from 0 to 100.")
        continue

    print(f"Thanks, recorded {marks} marks.")
    break
