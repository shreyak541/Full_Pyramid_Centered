# Full Pyramid (Centered)

This Python script prints a **full pyramid (centered)** using asterisks (`*`).

---

## What Is a Full Pyramid?

A **full pyramid** is a symmetric triangle with the tip at the top center.
- Each row contains an odd number of stars.
- Stars are centered by adding spaces to the left.

---

## How It Works

1. Prompts the user to enter the number of rows (`n`).
2. Uses a `for` loop from `1` to `n`.
3. For each row `i`:
   - Prints `(n - i)` spaces to center the stars.
   - Prints `(2*i - 1)` asterisks.

**Core Logic:**
```python
for i in range(1, n+1):
    print(" " * (n - i) + "*" * (2*i - 1))
```

## How to Run

Save the file as `full_pyramid.py` and run it:

```bash
python full_pyramid.py
```