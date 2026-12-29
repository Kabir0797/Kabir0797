#include <assert.h>
#include <stddef.h>
#include <stdio.h>

/* Search a sorted array. Return n if the target is absent. */
size_t first_match(const int values[], size_t n, int target)
{
    size_t lo = 0, hi = n;

    while (lo < hi) {
        size_t mid = lo + (hi - lo) / 2;
        if (values[mid] < target)
            lo = mid + 1;
        else
            hi = mid;
    }

    return lo < n && values[lo] == target ? lo : n;
}

int main(void)
{
    const int values[] = {2, 5, 8, 13, 21, 21, 55};
    const size_t n = sizeof values / sizeof values[0];
    const size_t index = first_match(values, n, 21);

    assert(index == 4);
    assert(first_match(values, n, 2) == 0);
    assert(first_match(values, n, 55) == n - 1);
    assert(first_match(values, n, 20) == n);
    assert(first_match(values, n, 56) == n);
    assert(first_match(NULL, 0, 21) == 0);
    printf("First match at index %zu\n", index);
    return 0;
}
