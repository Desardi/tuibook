import curses
from curses import wrapper


def main(stdscr):
    stdscr.clear()
    curses.curs_set(2)
    curses.start_color()
    HEIGHT, WIDTH = stdscr.getmaxyx()
    cadena = "Hola desde curses"
    LEN_CADENA = len(cadena)
    stdscr.addstr(
        int(HEIGHT/2), int(WIDTH/2) - int(LEN_CADENA/2), cadena, curses.A_BOLD
    )

    stdscr.refresh()
    stdscr.getch()


if __name__ == "__main__":
    wrapper(main)
