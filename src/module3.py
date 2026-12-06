# Module 3: Belady's Anomaly and Faults vs Frames
# Author: [Caleb Arhinful Abeiku]
from src.replacement import fifo, lru, optimal, clock

def analyze_frames(pages, max_frames=6):
    """
    Runs all algorithms across a range of frame sizes to see the trend.
    Returns a dictionary with results for each algorithm.
    """
    results = {'FIFO': [], 'LRU': [], 'Optimal': [], 'Clock': []}
    
    for frames in range(1, max_frames + 1):
        results['FIFO'].append(fifo(pages, frames)['faults'])
        results['LRU'].append(lru(pages, frames)['faults'])
        results['Optimal'].append(optimal(pages, frames)['faults'])
        results['Clock'].append(clock(pages, frames)['faults'])
        
    return results

def detect_belady_anomaly(pages, max_frames=6):
    """
    Finds instances where adding more frames increases page faults (Belady's Anomaly).
    Only FIFO typically suffers from this.
    """
    results = analyze_frames(pages, max_frames)
    anomalies = []
    
    # Check FIFO for anomalies
    fifo_faults = results['FIFO']
    for i in range(len(fifo_faults) - 1):
        frames_less = i + 1
        frames_more = i + 2
        faults_less = fifo_faults[i]
        faults_more = fifo_faults[i + 1]
        
        if faults_more > faults_less:
            anomalies.append({
                'frames': (frames_less, frames_more),
                'faults': (faults_less, faults_more)
            })
            
    return anomalies

def run_module3():
    print("\n--- Module 3: Belady's Anomaly & Faults vs Frames ---")
    from src.loader import load_reference_string
    import src.visualize as viz
    
    filename = input("Enter the filename (e.g., data/edge_case_belady.csv): ")
    try:
        pages = load_reference_string(filename)
    except FileNotFoundError:
        print("File not found! Check the path.")
        return

    max_frames_str = input("Enter max number of frames to test (default 6): ")
    max_frames = int(max_frames_str) if max_frames_str.isdigit() else 6

    print(f"\nAnalyzing {filename} with 1 to {max_frames} frames...")
    
    results = analyze_frames(pages, max_frames)
    anomalies = detect_belady_anomaly(pages, max_frames)

    print("\n--- Page Faults vs Frames ---")
    for algo, faults_list in results.items():
        print(f"{algo:8}: {faults_list}")

    print("\n--- Belady's Anomaly Detection (FIFO) ---")
    if anomalies:
        for a in anomalies:
            print(f"Anomaly found! {a['frames'][0]} frames -> {a['faults'][0]} faults, but {a['frames'][1]} frames -> {a['faults'][1]} faults.")
    else:
        print("No Belady's anomaly detected in this range.")

    # Generate the chart for Module 3
    import matplotlib.pyplot as plt
    
    frames_range = range(1, max_frames + 1)
    
    plt.figure(figsize=(10, 6))
    plt.plot(frames_range, results['FIFO'], marker='o', label='FIFO')
    plt.plot(frames_range, results['LRU'], marker='s', label='LRU')
    plt.plot(frames_range, results['Optimal'], marker='^', label='Optimal')
    plt.plot(frames_range, results['Clock'], marker='d', label='Clock')
    
    plt.title('Page Faults vs Number of Frames (Module 3)')
    plt.xlabel('Number of Frames')
    plt.ylabel('Number of Page Faults')
    plt.xticks(frames_range)
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.7)
    
    print("\nDisplaying chart... (Close the chart window to finish)")
    plt.show()