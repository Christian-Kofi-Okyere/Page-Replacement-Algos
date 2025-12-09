'''
Name: Christian Okyere
File: page_replacement.py
Description: This file contains a algorithms for the page_replacement simulations
Date: April 2025
'''

def first_in_first_out(ref, frame_size):
    frame, queue = [], []
    faults = 0
    for page in ref:
        if page not in frame:
            faults += 1
            if len(frame) < frame_size:
                frame.append(page)
                queue.append(page)
            else:
                old = queue.pop(0)
                idx = frame.index(old)
                frame[idx] = page
                queue.append(page)
    return faults


def least_recently_used(ref, frame_size):
    frame, usage = [], []
    faults = 0
    for page in ref:
        if page in frame:
            usage.remove(page)
            usage.append(page)
        else:
            faults += 1
            if len(frame) < frame_size:
                frame.append(page)
                usage.append(page)
            else:
                lru = usage.pop(0)
                idx = frame.index(lru)
                frame[idx] = page
                usage.append(page)
    return faults


def optimal_page_replacement(ref, frame_size):
    frame = []
    faults = 0
    for i, page in enumerate(ref):
        if page not in frame:
            faults += 1
            if len(frame) < frame_size:
                frame.append(page)
            else:
                future = ref[i+1:]
                farthest, to_replace = -1, None
                for p in frame:
                    dist = future.index(p) if p in future else float('inf')
                    if dist > farthest:
                        farthest, to_replace = dist, p
                idx = frame.index(to_replace)
                frame[idx] = page
    return faults
