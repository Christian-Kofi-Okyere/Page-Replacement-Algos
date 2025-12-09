'''
Name: Christian Okyere
File: beladys_anomaly.py
Description: This file contains a simulation of Belady's Anomaly
Date: April 2025
'''

import matplotlib.pyplot as plt
from page_replacement import first_in_first_out


def beladys_anomaly_demo(requested_pages, max_frame_size=10):
    faults_per_frame = []
    frame_sizes = list(range(1, max_frame_size + 1))

    for frame_size in frame_sizes:
        faults = first_in_first_out(requested_pages, frame_size)
        faults_per_frame.append(faults)

    plt.figure()
    plt.plot(frame_sizes, faults_per_frame, marker='o')
    for fs, f in zip(frame_sizes, faults_per_frame):
        plt.text(fs, f + 0.2, str(f), ha='center')

    plt.title("Belady's Anomaly Demonstration (FIFO)")
    plt.xlabel('Frame Size')
    plt.ylabel('Page Faults')
    plt.grid(True)
    plt.show()


def main():
    string = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
    beladys_anomaly_demo(string)


if __name__ == "__main__":
    main()
