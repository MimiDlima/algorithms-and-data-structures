def linear_search(values, target):
    for index, value in enumerate(values):
        if value == target:
            return index
    return -1


def binary_search(values, target):
    left, right = 0, len(values) - 1
    while left <= right:
        middle = (left + right) // 2
        if values[middle] == target:
            return middle
        if values[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return -1


def bubble_sort(values):
    result = values.copy()
    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for index in range(end):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = result[index + 1], result[index]
                swapped = True
        if not swapped:
            break
    return result


def selection_sort(values):
    result = values.copy()
    for index in range(len(result)):
        smallest = index
        for candidate in range(index + 1, len(result)):
            if result[candidate] < result[smallest]:
                smallest = candidate
        result[index], result[smallest] = result[smallest], result[index]
    return result


class Stack:
    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if not self._items:
            raise IndexError("stack is empty")
        return self._items.pop()

    def is_empty(self):
        return not self._items


class Queue:
    def __init__(self):
        self._items = []

    def enqueue(self, value):
        self._items.append(value)

    def dequeue(self):
        if not self._items:
            raise IndexError("queue is empty")
        return self._items.pop(0)

    def is_empty(self):
        return not self._items


if __name__ == "__main__":
    numbers = [7, 2, 9, 1, 5]
    print("Linear search:", linear_search(numbers, 9))
    sorted_numbers = bubble_sort(numbers)
    print("Sorted:", sorted_numbers)
    print("Binary search:", binary_search(sorted_numbers, 5))
