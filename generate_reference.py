'''
Name: Christian Okyere
File: generate_reference.py
Description: This file contains functions to generate a reference string
Date: April 2025
'''

import random

def generate_reference_no_locality(length):
    results = []

    for _ in range(length):
        ref = random.randint(0, length)
        results.append(ref)
    return results


def generate_reference_with_locality(length):
    results = []
    for i in range(length):
        offset = random.randint(-3, 3)
        current_position = i + offset
        current_position = max(0, min(current_position, length - 1))
        results.append(current_position)
    return results
