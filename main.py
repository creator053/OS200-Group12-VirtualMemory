from src.visualize import draw_comparison
from src.replacement import fifo, lru, optimal, clock

# This is a classic test string from class textbooks
pages = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1]
frames = 3

print(f"Testing Reference String: {pages}")
print(f"Number of Frames: {frames}\n")

# Run the algorithms
fifo_result = fifo(pages, frames)
lru_result = lru(pages, frames)
opt_result = optimal(pages, frames)

# Print the results
print(f"FIFO Page Faults: {fifo_result['faults']}")
print(f"LRU Page Faults:  {lru_result['faults']}")
print(f"Optimal Faults:   {opt_result['faults']}")

clock_result = clock(pages, frames)
print(f"Clock Page Faults: {clock_result['faults']}")

draw_comparison(pages, frames)