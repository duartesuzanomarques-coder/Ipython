"""Cookie Jar (CS50P, Problem Set 8).

A Jar holds a number of cookies, from 0 up to a fixed capacity.
"""


class Jar:
    def __init__(self, capacity=12):
        # The capacity must be a non-negative integer
        if not isinstance(capacity, int) or capacity < 0:
            raise ValueError("Capacity must be a non-negative integer")
        self._capacity = capacity
        self._size = 0  # every jar starts empty

    def __str__(self):
        # String repetition: one emoji per cookie ("" if the jar is empty)
        return "🍪" * self.size

    def deposit(self, n):
        # Adding n cookies cannot go over the jar's capacity
        if self.size + n > self.capacity:
            raise ValueError("Too many cookies: the jar would overflow")
        self._size += n

    def withdraw(self, n):
        # Cannot remove more cookies than there are in the jar
        if n > self.size:
            raise ValueError("Not enough cookies in the jar")
        self._size -= n

    # Read-only properties: the state only changes through deposit/withdraw
    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self._size