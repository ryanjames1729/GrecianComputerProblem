from itertools import product

# -------------------------------
# Data model (12 positions/columns, 4 concentric rings)
# Five layers total: 4 rotatable dials stacked above a fixed base.
# Each "layer" is a 4x12 grid (rings x columns), zeros are holes.
# Numbers are transcribed from the Puzzling.SE post. Zeros are holes.  [1]
# [1] https://puzzling.stackexchange.com/questions/114600/turn-the-dials-until-each-of-the-12-columns-add-up-to-42
# -------------------------------

# Dial 1 (top)
D1 = [
    [3,0,6,0,10,0,7,0,15,0,8,0],   # outer ring
    [0]*12,                        # ring 2
    [0]*12,                        # ring 3
    [0]*12,                        # inner ring
]

# Dial 2
D2 = [
    [6,17,7,3,0,6,0,11,11,6,11,0],
    [12,0,4,0,7,15,0,0,14,0,9,0],
    [0]*12,
    [0]*12,
]

# Dial 3
D3 = [
    [9,13,9,7,13,21,17,4,5,0,7,8],
    [21,6,15,4,9,18,11,26,14,1,12,0],
    [5,0,10,0,8,0,22,0,16,0,9,0],
    [0]*12,
]

# Dial 4
D4 = [
    [11,0,8,0,16,2,7,0,9,0,7,14],
    [14,12,3,8,9,0,9,20,12,3,6,0],
    [9,0,17,19,3,12,3,26,6,0,2,13],
    [6,0,10,0,10,0,1,0,9,0,12,0],
]

# Base (fixed; not rotated)
BASE = [
    [11,11,14,11,14,11,14,14,11,14,11,14],
    [4,5,6,7,8,9,10,11,12,13,14,15],
    [4,4,6,6,3,3,14,14,21,21,7,9],
    [8,3,4,12,2,5,10,7,16,8,9,8],
]

# Arrange layers from top (index 0) to bottom
LAYERS = [D1, D2, D3, D4, BASE]

TARGET = 42
N = 12  # columns/positions per ring

def rotate_ring(ring, k):
    k %= N
    return ring[-k:] + ring[:-k] if k else ring[:]

def rotate_layer(layer, k):
    # rotate all 4 rings of a dial together by k steps
    return [rotate_ring(r, k) for r in layer]

def columns_ok(layers):
    """Return True iff every column sums to TARGET using 'first visible' rule per ring."""
    for c in range(N):
        total = 0
        # For each ring (outer->inner), pick the first non-zero from topmost visible layer
        for ring_idx in range(4):
            val = 0
            for layer_idx in range(len(layers)):
                v = layers[layer_idx][ring_idx][c]
                if v != 0:
                    val = v
                    break
            total += val
        if total != TARGET:
            return False
    return True

def solve():
    # Try all 12^4 rotations for the four rotatable dials; base is fixed.
    for k1, k2, k3, k4 in product(range(N), repeat=4):
        stack = [
            rotate_layer(D1, k1),
            rotate_layer(D2, k2),
            rotate_layer(D3, k3),
            rotate_layer(D4, k4),
            BASE,  # fixed
        ]
        if columns_ok(stack):
            return (k1, k2, k3, k4), stack
    return None, None

def print_solution(rot, stack):
    k1, k2, k3, k4 = rot
    print(f"Solved with rotations (0..11, clockwise):")
    print(f"  Dial 1 (top): {k1}")
    print(f"  Dial 2      : {k2}")
    print(f"  Dial 3      : {k3}")
    print(f"  Dial 4      : {k4}\n")

    # Show the resulting per-column totals to verify 42
    print("Column totals (outer->inner first-visible across layers):")
    totals = []
    for c in range(N):
        col_sum = 0
        for ring_idx in range(4):
            # find first nonzero from top to bottom for this ring/column
            for layer_idx in range(len(stack)):
                v = stack[layer_idx][ring_idx][c]
                if v != 0:
                    col_sum += v
                    break
        totals.append(col_sum)
    print(totals)

if __name__ == "__main__":
    rotations, final_stack = solve()
    if rotations:
        print_solution(rotations, final_stack)
    else:
        print("No solution found.")
