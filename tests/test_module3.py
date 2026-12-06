# Unit test for Module 3: Belady's Anomaly
# Author: [Your Name]
import pytest
from src.module3 import detect_belady_anomaly

def test_belady_anomaly_detection():
    # Hand-worked answer from class: The classic Belady's Anomaly sequence
    reference_string = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
    
    # Run our detection function for up to 4 frames
    anomalies = detect_belady_anomaly(reference_string, max_frames=4)
    
    # We expect exactly 1 anomaly to be found
    assert len(anomalies) == 1, "Should find exactly one anomaly"
    
    # Check that the anomaly matches our hand-worked answer: 
    # 3 frames -> 9 faults, 4 frames -> 10 faults
    anomaly = anomalies[0]
    assert anomaly['frames'] == (3, 4), "Anomaly should occur between 3 and 4 frames"
    assert anomaly['faults'] == (9, 10), "Faults should go from 9 to 10"