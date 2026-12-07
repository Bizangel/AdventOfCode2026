from math import ceil
from pickletools import optimize

with open('input.txt', 'r') as fhandle:
    barcodes = fhandle.read().strip().splitlines()

fat_barcode = ''.join(barcodes)

# print(fat_barcode)

def is_repeat(s, sub):
    if len(sub) > len(s):
        return False

    repeated = (len(s) // len(sub) + 1) * sub
    return s in repeated # fully contained or identical - i.e. it can be trimmed

def is_valid_possibility(equalsubset):
    pos = set(equalsubset)
    if len(pos) == 1: # doable regardless
        return True
    if len(pos) == 2 and "?" in pos: # ? can assume the value in the set
        return True
    # can't assume multiple values
    return False

def consider_n(barcode: str, split: int):
    padded = barcode.ljust(((len(barcode) + split - 1) // split) * split, "?")
    equals = [[padded[i*split+offset] for i in range(len(padded) // split)] for offset in range(split)]
    valid_sets = [is_valid_possibility(x) for x in equals]
    return all(valid_sets)

def optimize_barcode(barcode):
    for i in range(1, len(barcode) + 1):
        if consider_n(barcode, i):
            return i
    raise ValueError(f"unable to optimize {barcode}")

print(optimize_barcode(fat_barcode))
