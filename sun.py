from __builtins__ import *

n = get_world_size()
global most_petals


def till_row():
    for i in range(n):
        harvest()
        if get_ground_type() != Grounds.Soil:
            till()
        move(East)


def plant_row():
    local_max = 0
    for i in range(n):
        plant(Entities.Sunflower)
        num_petals = measure()
        if num_petals != None and num_petals > local_max:
            local_max = num_petals
        move(East)
    return local_max


def harvest_max_row():
    global most_petals
    for i in range(n):
        if measure() != None and measure() == most_petals:
            harvest()
        move(East)


def harvest_row():
    for i in range(n):
        harvest()
        move(East)


def sun(until):
    global most_petals
    clear()
    while get_pos_y() != n - 1:
        move(South)

    for batch in range(n // 8):
        for i in range(8):
            spawn_drone(till_row)
            move(South)
        while num_drones() > 8:
            print("waiting")

    while 1:
        handles = []
        for batch in range(n // 8):
            for i in range(8):
                handle = spawn_drone(plant_row)
                if handle != None:
                    handles.append(handle)
                move(South)
            while num_drones() > 8:
                print("waiting")

        results = []
        for h in handles:
            results.append(wait_for(h))
        most_petals = max(results)

        for batch in range(n // 8):
            for i in range(8):
                spawn_drone(harvest_max_row)
                move(South)
            while num_drones() > 8:
                print("waiting")

        for batch in range(n // 8):
            for i in range(8):
                spawn_drone(harvest_row)
                move(South)
            while num_drones() > 8:
                print("waiting")

        if num_items(Items.Power) > until:
            return
