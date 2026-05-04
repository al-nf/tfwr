from __builtins__ import *

n = get_world_size()


def till_row():
    for i in range(n):
        harvest()
        if get_ground_type() != Grounds.Soil:
            till()
        move(East)


def harvest_row():
    left = 0
    right = 1
    for i in range(n):
        plant(Entities.Pumpkin)
        if i == 0:
            left = measure()
        if i == n - 1:
            right = measure()
        if left != None and right != None and left == right:
            harvest()
        move(East)


def pumpkin():
    if num_items(Items.Carrot) < 1000:
        return
    if num_items(Items.Power) < 30:
        return
    clear()
    while get_pos_y() != n - 1:
        move(South)

    for i in range(max_drones()):
        spawn_drone(till_row)
        move(South)
    move(North)
    till_row()
    move(South)

    while 1:
        for i in range(max_drones()):
            spawn_drone(harvest_row)
            move(South)
        move(North)
        harvest_row()
        move(South)
        if num_items(Items.Carrot) < 1000:
            return
