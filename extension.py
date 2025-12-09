'''
Name: Christian Okyere
File: extension.py
Description: This file contains LFU and MFU algorithms for the page_replacement simulations
Date: April 2025
'''

from collections import Counter

def least_frequently_used(reference_string, frame_size):
    frame = []
    freq = Counter()
    faults = 0
    for page in reference_string:
        freq[page] += 1
        if page not in frame:
            faults += 1
            if len(frame) < frame_size:
                frame.append(page)
            else:
                # Find LFU page manually
                lfu = frame[0]
                for p in frame:
                    if freq[p] < freq[lfu]:
                        lfu = p
                idx = frame.index(lfu)
                frame[idx] = page
    return faults


def most_frequently_used(reference_string, frame_size):
    frame = []
    freq = Counter()
    faults = 0
    for page in reference_string:
        freq[page] += 1
        if page not in frame:
            faults += 1
            if len(frame) < frame_size:
                frame.append(page)
            else:
                # Find MFU page manually
                mfu = frame[0]
                for p in frame:
                    if freq[p] > freq[mfu]:
                        mfu = p
                idx = frame.index(mfu)
                frame[idx] = page
    return faults
