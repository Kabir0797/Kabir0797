# Hi, I'm Kabir Khatavkar

I'm a computer science student focused on AI and machine learning. I use **C** to practice data structures and **Python** to explore datasets, test ideas and visualize results.

## How I study algorithms

I like to trace a small example before writing code. Take binary search. How many numbers do we need to check to find **21** in a sorted list of seven?

![Binary search for 21 checks 13, then 34, then 21. The remaining candidates shrink from seven to three to one.](./assets/binary-search.svg)

Three checks. After 13, only the three values to its right can contain the answer. After 34, only 21 remains.

<details>
<summary>Try the Python example</summary>

The function returns the zero-based index of the target in a sorted list, or `-1` if it's missing.

```python
def binary_search(values, target):
    left, right = 0, len(values) - 1
    while left <= right:
        mid = (left + right) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


print(binary_search([2, 5, 8, 13, 21, 34, 55], 21))  # 4
```

</details>

## Coursework

[Python coursework index](https://github.com/Kabir0796/Python-mini-project) · Five assignments covering collections, file storage, object-oriented programming and data analysis.
