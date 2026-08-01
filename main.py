import curses
from curses import wrapper


def main(stdscr):
    stdscr.clear()
    HEIGHT, WIDTH = stdscr.getmaxyx()
    cadena = "Hola desde curses"
    LEN_CADENA = len(cadena)
    stdscr.addstr(int(HEIGHT/2), int(WIDTH/2) - int(LEN_CADENA/2), cadena)
    stdscr.refresh()
    stdscr.getch()


if __name__ == "__main__":
    wrapper(main)
