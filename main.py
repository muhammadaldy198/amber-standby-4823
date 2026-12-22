"""Boarding-pass printer excuse."""
import os
EXCUSE = "I chewed Marco's boarding pass at 5:55; gate 9 now calls him standby forever."
def main():
    assert 1 <= len(EXCUSE) <= 160 and "\n" not in EXCUSE
    os.makedirs("/output", exist_ok=True)
    open("/output/entry.txt", "w", encoding="utf-8").write(EXCUSE + "\n")
if __name__ == "__main__":
    main()
