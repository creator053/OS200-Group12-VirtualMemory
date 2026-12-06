from src.replacement import fifo, lru, optimal, clock
from src.visualize import draw_comparison
from src.loader import load_reference_string
from src.module3 import run_module3

def run_simulation():
    print("\n--- Virtual Memory Simulator ---")
    print("1. Run Module 2 (Page Replacement Algorithms)")
    print("2. Run Module 3 (Belady's Anomaly & Frame Analysis)")
    
    choice = input("Select a module (1 or 2): ")
    
    if choice == '2':
        run_module3()
        return # Exit so it doesn't run module 2 afterwards
        
    # --- Original Module 2 code below ---
    print("\n--- Module 2: Page Replacement ---")
    print("Available files: test1.csv, edge_case_belady.csv")
    
    # Ask for the filename
    filename = input("Enter the filename (e.g., data/test1.csv): ")
    
    try:
        pages = load_reference_string(filename)
    except FileNotFoundError:
        print("File not found! Make sure you typed it exactly like 'data/test1.csv'")
        return

    print(f"\nLoaded {len(pages)} references from {filename}")
    print(f"Reference String: {pages}")
    
    # Ask for frames
    try:
        frames_input = input("\nEnter the number of frames (e.g., 3): ")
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