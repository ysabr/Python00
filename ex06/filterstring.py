import sys
from ft_filter import ft_filter


def main():
    """Filters words from a string based on length."""
    try:
        assert len(sys.argv) == 3, "the arguments are bad"
        try:
            n = int(sys.argv[2])
        except ValueError:
            raise AssertionError("the arguments are bad")
        s = sys.argv[1]
        result = ft_filter(lambda word: len(word) > n, s.split(' '))
        print(result)
    except AssertionError as e:
        print(f"AssertionError: {e}")


if __name__ == "__main__":
    main()
