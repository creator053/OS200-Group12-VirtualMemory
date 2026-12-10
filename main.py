from src.replacement import fifo, lru, optimal, clock
from src.visualize import draw_comparison
from src.loader import load_reference_string
import src.module3 as module3
import module1_paging

def run_simulation():
    print("\n--- Virtual Memory Simulator ---")
    print("Select a module to run:")
    print("1. Module 1: Paging + TLB (Daniel)")
    print("2. Module 2: Page Replacement Algorithms (Reginald)")
    print("3. Module 3: Belady's Anomaly (Caleb)")
    
    choice = input("\nEnter 1, 2, or 3 (Press ENTER for Module 2): ")
    
    if choice == '1':
        import runpy
        runpy.run_path("module1_paging.py", run_name="__main__")
        return
        
    if choice == '3':
        module3.run_module3()
        return

    # --- Reginald's Module 2 code ---
    # If they chose '2' (or just hit Enter), it runs this part
    print("\n--- Module 2: Page Replacement ---")
    print("Available files: test1.csv, test2.csv, edge_case_belady.csv")
    
    filename = input("Enter filename (Press ENTER for data/test1.csv): ")
    if filename == "":
        filename = "data/test1.csv"
    elif not filename.startswith("data/"):
        filename = "data/" + filename

    try:
        pages = load_reference_string(filename)
    except FileNotFoundError:
        print("File not found! Make sure you typed it exactly like 'data/test1.csv'")
        return

    print(f"\nLoaded {len(pages)} references from {filename}")
    
    try:
        frames_input = input("\nEnter the number of frames (e.g., 3): ")
        frames = int(frames_input) if frames_input else 3
    except ValueError:
        print("Invalid input. Defaulting to 3 frames.")
        frames = 3

    print(f"\nRunning with {frames} frames...\n")

    fifo_result = fifo(pages, frames)
    lru_result = lru(pages, frames)
    opt_result = optimal(pages, frames)
    clock_result = clock(pages, frames)

    print(f"FIFO Page Faults: {fifo_result['faults']}")
    print(f"LRU Page Faults:  {lru_result['faults']}")
    print(f"Optimal Faults:   {opt_result['faults']}")
    print(f"Clock Page Faults: {clock_result['faults']}")

    draw_comparison(pages, frames)

if __name__ == "__main__":
    run_simulation()