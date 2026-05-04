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

    for batch in range(n // 8):
        for i in range(8):
            if i != n - 1 and i != n - 2:
                spawn_drone(till_row)
            move(South)
        while num_drones() > 8:
            print("waiting")

    while 1:
        for batch in range(n // 8):
            for i in range(8):
                if i != n - 1 and i != n - 2:
                    spawn_drone(harvest_row)
                move(South)
            while num_drones() > 8:
                print("waiting")
        if num_items(Items.Carrot) < 1000:
            return
