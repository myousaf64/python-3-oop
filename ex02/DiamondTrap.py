from S1E7 import Baratheon, Lannister


class King(Baratheon, Lannister):
    """Joffrey: a king born from a diamond inheritance.

    Python resolves the diamond with C3 linearization, so Baratheon wins
    over Lannister and the king keeps the Baratheon traits. The physical
    traits are exposed through properties, so they can be changed while
    the instance dictionary stays readable.
    """

    def __init__(self, first_name: str, is_alive: bool = True) -> None:
        """Build the king through the C3 linearization of its parents."""
        super().__init__(first_name, is_alive)

    def get_eyes(self) -> str:
        """Return the eye colour of the king."""
        return self.__dict__["eyes"]

    def set_eyes(self, eyes: str) -> None:
        """Set the eye colour of the king."""
        self.__dict__["eyes"] = eyes

    def get_hairs(self) -> str:
        """Return the hair colour of the king."""
        return self.__dict__["hairs"]

    def set_hairs(self, hairs: str) -> None:
        """Set the hair colour of the king."""
        self.__dict__["hairs"] = hairs

    eyes = property(get_eyes, set_eyes)
    hairs = property(get_hairs, set_hairs)


def main() -> None:
    """Show that the king keeps the Baratheon traits and can change them."""
    joffrey = King("Joffrey")
    print(joffrey.__dict__)
    joffrey.set_eyes("blue")
    joffrey.set_hairs("light")
    print(joffrey.get_eyes())
    print(joffrey.get_hairs())
    print(joffrey.__dict__)


if __name__ == "__main__":
    main()
