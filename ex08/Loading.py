import os


def ft_tqdm(lst: range) -> None:
    """Decorate an iterable object, returning an iterator which acts to
print a dynamically updating progressbar."""
    total = len(lst)
    try:
        cols = os.get_terminal_size().columns
    except OSError:
        cols = 80
    for i, item in enumerate(lst, 1):
        percent = i / total
        percent_str = f"{int(percent * 100)}%"
        counter = f"{i}/{total}"
        bar_space = cols - len(percent_str) - len(counter) - 5
        filled = int(bar_space * percent)
        empty = bar_space - filled
        bar = '=' * filled + '>' + ' ' * empty
        print(f"\r{percent_str}|[{bar}]| {counter}", end='', flush=True)
        yield item
    print()
