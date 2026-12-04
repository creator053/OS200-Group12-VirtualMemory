# OS200 Virtual Memory Simulator

## Group Members & Modules
*   **Reginald Boadu** - Module 2 (Page Replacement) & Module 3 (Belady's Anomaly), Shared Code, Visualisation.

## Features
*   Implements FIFO, LRU, Optimal, and Clock page replacement algorithms.
*   Reads reference strings from CSV files.
*   Interactive CLI allows changing the number of frames on the fly.
*   Generates matplotlib bar charts to visually compare algorithms.
*   Includes automated unit tests using pytest.

## How to Install
1. Make sure Python is installed.
2. Install dependencies:
   `pip install -r requirements.txt`

## How to Run
1. Run the main script:
   `python main.py`
2. Enter the filename (e.g., `data/test1.csv` or `data/edge_case_belady.csv`).
3. Enter the number of frames (e.g., `3`).

## How to Test
Run the automated tests with:
`python -m pytest`