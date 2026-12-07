# OS200 Virtual Memory Simulator

## Group Members & Modules
*   **Caleb Arhinful Abeiku** - Module 3 (Belady's Anomaly & Frame Analysis)
*   **Reginald Boadu** - Module 2 (Page Replacement), Shared Code, Visualisation.
*   **Issah Daniel Wunimi** - Module 1 (Paging Address Translation with TLB)

## Features
*   Implements FIFO, LRU, Optimal, and Clock page replacement algorithms (Module 2).
*   Analyzes page faults across varying frame counts to detect Belady's Anomaly (Module 3).
*   Reads reference strings from CSV files.
*   Interactive CLI allows choosing modules and changing parameters (frames) on the fly.
*   Generates matplotlib charts: a bar chart for Module 2, and a line chart (Faults vs. Frames) for Module 3.
*   Includes automated unit tests using pytest for both modules.

## How to Install
1. Make sure Python is installed.
2. Install dependencies:
   `pip install -r requirements.txt`

## How to Run
1. Run the main script:
   `python main.py`
2. Select the module you want to run (1 for Module 2, 2 for Module 3).
3. Enter the filename (e.g., `data/test1.csv` or `data/edge_case_belady.csv`).
4. Enter the number of frames (or max frames to test for Module 3).

## How to Test
Run the automated tests with:
`python -m pytest`