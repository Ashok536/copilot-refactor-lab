"""Basic list-processing utilities."""

def bubble_sort(arr):
    """Sort a list in ascending order using bubble sort.

    Args:
        arr (list): Values to sort. The list is modified in place.

    Returns:
        list: The sorted list.
    """
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr



def sum_of_squares(numbers):
    """Calculate the sum of the squares of the supplied numbers.

    Args:
        numbers (iterable): Numeric values to square and sum.

    Returns:
        int or float: The sum of each value multiplied by itself.
    """
    return sum(x * x for x in numbers)
