import matplotlib.pyplot as plt
from src.replacement import fifo, lru, optimal, clock

def draw_comparison(pages, num_frames):
    # Run all algorithms
    results = {
        "FIFO": fifo(pages, num_frames)["faults"],
        "LRU": lru(pages, num_frames)["faults"],
        "Optimal": optimal(pages, num_frames)["faults"],
        "Clock": clock(pages, num_frames)["faults"]
    }

    # Prepare data for the chart
    algorithms = list(results.keys())
    faults = list(results.values())
    
    # Create the bar chart
    plt.figure(figsize=(8, 5))
    bars = plt.bar(algorithms, faults, color=['#ff9999', '#66b3ff', '#99ff99', '#ffcc99'])
    
    # Add labels and title
    plt.xlabel('Page Replacement Algorithm')
    plt.ylabel('Number of Page Faults')
    plt.title(f'Page Fault Comparison ({len(pages)} references, {num_frames} frames)')
    
    # Add the exact numbers on top of the bars
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, yval + 0.2, int(yval), ha='center', va='bottom')

    # Show the chart
    plt.show()