from __builtins__ import *


def drone_task():
    while 1:
        use_item(Items.Fertilizer)
        harvest()


def weird():
    n = get_world_size()
    clear()
    while get_pos_y() != n - 1:
        move(South)

    while num_drones() < max_drones():
        spawn_drone(drone_task)
        move(East)
