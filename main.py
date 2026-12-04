from src.replacement import fifo, lru, optimal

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