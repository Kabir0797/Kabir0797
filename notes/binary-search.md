# Which 21 did you find?

[Back to the profile](../README.md) · [C implementation](../first_match.c)

In this array, there's only one 21. Binary search checks 13, then 34, then 21. The answer is index 4, counting from zero.

![A three-step search for 21](../assets/binary-search.svg)

Now replace 34 with another 21. The second check lands on a match at index 5. If you need the **first** 21, stopping there gives the wrong index.

| Index | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Value | 2 | 5 | 8 | 13 | **21** | **21** | 55 |

## The change

Keep two boundaries. Everything before `lo` is smaller than the target. Everything from `hi` onward is at least as large. When a value equals the target, move `hi` to that index and keep looking left.

| Range to search | Middle index | Value | Update |
| --- | --- | --- | --- |
| [0, 7) | 3 | 13 | Set lo to 4 |
| [4, 7) | 5 | 21 | Set hi to 5 |
| [4, 5) | 4 | 21 | Set hi to 4 |

The boundaries meet at index 4. Check that the index is in bounds and the value equals the target. This last check distinguishes a match from a place to insert a missing number.

## Trace it in Python

```python
values = [2, 5, 8, 13, 21, 21, 55]
target = 21
lo, hi = 0, len(values)
while lo < hi:
    mid = (lo + hi) // 2
    print(lo, hi, mid, values[mid])
    if values[mid] < target:
        lo = mid + 1
    else:
        hi = mid

print(lo if lo < len(values) and values[lo] == target else "absent")
```

## Run the C version

Download [first_match.c](../first_match.c) and compile it with a C11 compiler.

```sh
cc -std=c11 -Wall -Wextra -pedantic first_match.c -o first_match
./first_match
```

The C function returns the array length when the value is absent. The program checks duplicates, both endpoints, missing values and an empty array.
