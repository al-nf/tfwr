from __builtins__ import *

n = get_world_size()


def sum(nums):
    sum = 0
    for n in nums:
        sum += n
    return sum


def sort_row():
    swaps = -1
    for i in range(n):
        if measure() != None and measure(East) < measure():
            swap(East)
            swaps += 1
        move(East)
    return swaps


def sort_col():
    swaps = -1
    for i in range(n):
        if measure() != None and measure(South) > measure():
            swap(South)
            swaps += 1
        move(South)
    return swaps


def till_and_plant_row():
    for i in range(n):
        harvest()
        if get_ground_type() != Grounds.Soil:
            till()
        plant(Entities.Cactus)
        move(East)


def cactus():
    clear()
    while get_pos_y() != n - 1:
        move(South)

    for i in range(max_drones()):
        spawn_drone(till_and_plant_row)
        move(South)
    move(North)
    till_and_plant_row()
    move(South)

    while 1:
        while 1:
            handles = []
            for i in range(max_drones()):
                handle = spawn_drone(sort_row)
                if handle != None:
                    handles.append(handle)
                move(South)
            move(North)
            last = sort_row()
            move(South)

            results = []
            for h in handles:
                results.append(wait_for(h))
            if sum(results) + last == 0:
                break
        while 1:
            handles = []
            for i in range(max_drones()):
                handle = spawn_drone(sort_col)
                if handle != None:
                    handles.append(handle)
                move(East)
            move(West)
            last = sort_col()
            move(East)
            results = []
            for h in handles:
                results.append(wait_for(h))
            if sum(results) + last == 0:
                harvest()
                clear()
                while get_pos_y() != n - 1:
                    move(South)

                for i in range(max_drones()):
                    spawn_drone(till_and_plant_row)
                    move(South)
                move(North)
                till_and_plant_row()
                move(South)
                break
