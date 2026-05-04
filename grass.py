from __builtins__ import *


def grass():
    n = get_world_size()
    clear()
    while get_pos_y() != n - 1:
        move(South)

    while 1:
        for i in range(n):
            for j in range(n):
                harvest()
                move(East)
            move(South)
