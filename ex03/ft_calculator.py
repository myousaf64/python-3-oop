class calculator:
    """Apply an operation between a vector and a scalar.

    Every operation updates the stored vector in place and prints the
    result, so a chain of operations works on the previous result.
    """

    def __init__(self, vector: list[float]) -> None:
        """Store the vector the operations apply to."""
        self.vector = vector

    def __add__(self, object) -> None:
        """Add the scalar to every element, then print the vector."""
        self.vector = [value + object for value in self.vector]
        print(self.vector)

    def __mul__(self, object) -> None:
        """Multiply every element by the scalar, then print the vector."""
        self.vector = [value * object for value in self.vector]
        print(self.vector)

    def __sub__(self, object) -> None:
        """Subtract the scalar from every element, then print the vector."""
        self.vector = [value - object for value in self.vector]
        print(self.vector)

    def __truediv__(self, object) -> None:
        """Divide every element by the scalar, then print the vector.

        A scalar equal to zero prints an error and leaves the vector as
        it is, because a division by zero has no result.
        """
        if object == 0:
            print("Error: division by zero is not allowed")
            return
        self.vector = [value / object for value in self.vector]
        print(self.vector)


def main() -> None:
    """Show the four operations between a vector and a scalar."""
    v1 = calculator([0.0, 1.0, 2.0, 3.0, 4.0, 5.0])
    v1 + 5
    print("---")
    v2 = calculator([0.0, 1.0, 2.0, 3.0, 4.0, 5.0])
    v2 * 5
    print("---")
    v3 = calculator([10.0, 15.0, 20.0])
    v3 - 5
    v3 / 5
    v3 / 0


if __name__ == "__main__":
    main()
