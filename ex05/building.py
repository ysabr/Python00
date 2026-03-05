import sys
import string


def main():
    """Counts character types in a string."""
    try:
        assert len(sys.argv) <= 2, "more than one argument is provided"
        if len(sys.argv) == 1:
            print("What is the text to count?")
            text = sys.stdin.readline()
        else:
            text = sys.argv[1]
        upper = sum(1 for c in text if c.isupper())
        lower = sum(1 for c in text if c.islower())
        punctuation = sum(1 for c in text if c in string.punctuation)
        spaces = sum(1 for c in text if c.isspace())
        digits = sum(1 for c in text if c.isdigit())
        print(f"The text contains {len(text)} characters:")
        print(f"{upper} upper letters")
        print(f"{lower} lower letters")
        print(f"{punctuation} punctuation marks")
        print(f"{spaces} spaces")
        print(f"{digits} digits")
    except AssertionError as e:
        print(f"AssertionError: {e}")


if __name__ == "__main__":
    main()
