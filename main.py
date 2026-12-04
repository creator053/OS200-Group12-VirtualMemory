from src.replacement import fifo, lru, optimal, clock
from src.visualize import draw_comparison

def run_simulation():
    # Classic textbook test string
    pages = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1]
    
    print("\n--- Virtual Memory Simulator ---")
    print(f"Reference String: {pages}")
    
    # Ask the user for input
    try:
        frames_input = input("Enter the number of frames (e.g., 3): ")
        frames = int(frames_input)
    except ValueError:
        print("Invalid input. Defaulting to 3 frames.")
        frames = 3

    print(f"\nRunning with {frames} frames...\n")

    # Run the algorithms
    fifo_result = fifo(pages, frames)
    lru_result = lru(pages, frames)
    opt_result = optimal(pages, frames)
    clock_result = clock(pages, frames)

    # Print the results
    print(f"FIFO Page Faults: {fifo_result['faults']}")
    print(f"LRU Page Faults:  {lru_result['faults']}")
    print(f"Optimal Faults:   {opt_result['faults']}")
    print(f"Clock Page Faults: {clock_result['faults']}")

    # Show the chart
    draw_comparison(pages, frames)

if __name__ == "__main__":
    run_simulation()