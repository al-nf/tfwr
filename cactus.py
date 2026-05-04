from __builtins__ import *


def cactus():
    n = get_world_size()
    clear()
    while get_pos_y() != n - 1:
        move(South)

    if 1:
        for i in range(n):
            for j in range(n):
                harvest()
                if get_ground_type() != Grounds.Soil:
                    till()
                    plant(Entities.Cactus)
                move(East)
            move(South)

    while 1:
        for _ in range(n * n):
            swaps = 0
            for i in range(n):
                for j in range(n):
                    if measure != None:
                        if measure(East) > measure():
                            swap(East)
                            swaps += 1
                    move(East)
                move(South)
            if swaps < 100:
                harvest()
                break
