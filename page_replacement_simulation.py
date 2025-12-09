'''
Name: Christian Okyere
File: page_replacement_simulation.py
Description: This file contains a simulation to compare the number of page faults for algorithms
Date: April 2025
'''

import matplotlib.pyplot as plt
from generate_reference import generate_reference_no_locality, generate_reference_with_locality
from extension import most_frequently_used, least_frequently_used
from page_replacement import first_in_first_out, least_recently_used, optimal_page_replacement

def simulate_locality_only(runs=5, frame_size=5, ref_length=100):
    fifo_faults, lru_faults, opt_faults = [], [], []
    mfu_faults , lfu_faults = [], []

    for _ in range(runs):
        ref = generate_reference_with_locality(ref_length)
        fifo_faults.append(first_in_first_out(ref, frame_size))
        lru_faults.append(least_recently_used(ref, frame_size))
        opt_faults.append(optimal_page_replacement(ref, frame_size))
        lfu_faults.append(least_frequently_used(ref, frame_size))
        mfu_faults.append(most_frequently_used(ref, frame_size))

    avg_fifo = sum(fifo_faults) / runs
    avg_lru = sum(lru_faults) / runs
    avg_opt = sum(opt_faults) / runs
    avg_lfu = sum(lfu_faults) / runs
    avg_mfu = sum(mfu_faults) / runs

    algorithms = ['FIFO', 'LRU', 'Optimal']
    averages = [avg_fifo, avg_lru, avg_opt]
    algorithms = ['FIFO', 'LRU', 'Optimal', 'LFU', 'MFU']
    averages = [avg_fifo, avg_lru, avg_opt, avg_lfu, avg_mfu]

    plt.figure()
    plt.bar(algorithms, averages)
    plt.title('Average Page Faults (With Locality)')
    plt.grid(False)
    plt.ylabel('Average Page Faults')
    plt.show()


def simulate_with_vs_without_locality(runs=5, frame_size=5, ref_length=100):
    fifo_local, fifo_no = [], []
    lru_local, lru_no = [], []
    opt_local, opt_no = [], []
    lfu_local, lfu_no = [], []
    mfu_local, mfu_no = [], []

    for _ in range(runs):
        ref_local = generate_reference_with_locality(ref_length)
        ref_no = generate_reference_no_locality(ref_length)

        fifo_local.append(first_in_first_out(ref_local, frame_size))
        lru_local.append(least_recently_used(ref_local, frame_size))
        opt_local.append(optimal_page_replacement(ref_local, frame_size))
        lfu_local.append(least_frequently_used(ref_local, frame_size))
        mfu_local.append(most_frequently_used(ref_local, frame_size))

        fifo_no.append(first_in_first_out(ref_no, frame_size))
        lru_no.append(least_recently_used(ref_no, frame_size))
        opt_no.append(optimal_page_replacement(ref_no, frame_size))
        lfu_no.append(least_frequently_used(ref_no, frame_size))
        mfu_no.append(most_frequently_used(ref_no, frame_size))

    avg_fifo_local = sum(fifo_local) / runs
    avg_fifo_no = sum(fifo_no) / runs
    avg_lru_local = sum(lru_local) / runs
    avg_lru_no = sum(lru_no) / runs
    avg_opt_local = sum(opt_local) / runs
    avg_opt_no = sum(opt_no) / runs
    avg_lfu_local = sum(lfu_local) / runs
    avg_lfu_no = sum(lfu_no) / runs
    avg_mfu_local = sum(mfu_local) / runs
    avg_mfu_no = sum(mfu_no) / runs


    algorithms = ['FIFO', 'LRU', 'Optimal', 'LFU', 'MFU']
    avg_with = [avg_fifo_local, avg_lru_local, avg_opt_local, avg_lfu_local, avg_mfu_local]
    avg_without = [avg_fifo_no, avg_lru_no, avg_opt_no, avg_lfu_no, avg_mfu_no]

    x = range(len(algorithms))

    plt.figure()
    plt.bar([p - 0.2 for p in x], avg_with, width=0.4, label='With Locality', color='lightcoral')
    plt.bar([p + 0.2 for p in x], avg_without, width=0.4, label='Without Locality', color='khaki')
    plt.xticks(x, algorithms)
    plt.ylabel('Average Page Faults')
    plt.title('Effect of Locality on Page Faults')
    plt.grid(False)
    plt.legend()
    plt.show()


def main():
    print("Running Simulation: Locality Only")
    simulate_locality_only()
    print("Running Simulation: With vs Without Locality")
    simulate_with_vs_without_locality()


if __name__ == "__main__":
    main()

