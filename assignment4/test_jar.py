import pytest

from jar import Jar


def test_init():
    # Default capacity is 12 and every new jar starts empty
    jar = Jar()
    assert jar.capacity == 12
    assert jar.size == 0
    # Custom capacities, including the edge case 0
    assert Jar(5).capacity == 5
    assert Jar(0).capacity == 0
    # A negative capacity is invalid
    with pytest.raises(ValueError):
        Jar(-1)


def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"


def test_deposit():
    jar = Jar(10)
    jar.deposit(3)
    assert jar.size == 3
    # Filling the jar exactly to its capacity is allowed
    jar.deposit(7)
    assert jar.size == 10
    # One more cookie would overflow the jar
    with pytest.raises(ValueError):
        jar.deposit(1)
    # A failed deposit leaves the jar unchanged
    assert jar.size == 10


def test_withdraw():
    jar = Jar()
    jar.deposit(8)
    jar.withdraw(3)
    assert jar.size == 5
    # Emptying the jar completely is allowed
    jar.withdraw(5)
    assert jar.size == 0
    # There are no cookies left to take
    with pytest.raises(ValueError):
        jar.withdraw(1)
