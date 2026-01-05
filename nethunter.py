import threading
import curses
from core.sniffer import start
from ui.terminal import draw
from web.dashboard import run

threading.Thread(target=start, daemon=True).start()
threading.Thread(target=run, daemon=True).start()

curses.wrapper(draw)
