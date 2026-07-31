import curses
from curses import wrapper


def main(stdscr):
    stdscr.clear()
    stdscr.refresh()


if __name__ == "__main__":
    wrapper(main)
