# Unit tests for Module 2: Page Replacement
# Hand-worked answers from the classic textbook string
from src.replacement import fifo, lru, optimal, clock

CLASSIC_STRING = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1]

def test_fifo_3_frames():
    assert fifo(CLASSIC_STRING, 3)["faults"] == 15

def test_lru_3_frames():
    assert lru(CLASSIC_STRING, 3)["faults"] == 12

def test_optimal_3_frames():
    assert optimal(CLASSIC_STRING, 3)["faults"] == 9

def test_clock_3_frames():
    assert clock(CLASSIC_STRING, 3)["faults"] == 14