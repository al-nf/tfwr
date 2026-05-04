from __builtins__ import *

n = get_world_size()


def harvest_row():
    for i in range(n):
        harvest()
        move(East)


def grass():
    clear()
    while get_pos_y() != n - 1:
        move(South)

    while 1:
        for i in range(max_drones()):
            spawn_drone(harvest_row)
            move(South)
        move(North)
        harvest_row()
        move(South)
