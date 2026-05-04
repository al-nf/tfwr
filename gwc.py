from __builtins__ import *

n = get_world_size()


def till_row():
    for i in range(n):
        harvest()
        if get_ground_type() != Grounds.Soil:
            till()
        move(East)


def plant_row(entity: Entity):
    for i in range(n):
        harvest()
        if get_water() < 0.5:
            use_item(Items.Water)
        plant(entity)
        move(East)


def gwc(until):
    if num_items(Items.Power) < 30 and num_items(Items.Carrot) > until:
        return
    clear()
    while get_pos_y() != n - 1:
        move(South)

    plant_order = [
        Entities.Tree,
        Entities.Carrot,
        Entities.Tree,
        Entities.Carrot,
        Entities.Tree,
        Entities.Carrot,
        Entities.Tree,
        Entities.Carrot,
        Entities.Tree,
        Entities.Carrot,
        Entities.Tree,
        Entities.Carrot,
        Entities.Tree,
        Entities.Carrot,
        Entities.Tree,
        Entities.Carrot,
        Entities.Tree,
        Entities.Carrot,
        Entities.Tree,
        Entities.Carrot,
        Entities.Grass,
        Entities.Grass,
        Entities.Grass,
        Entities.Grass,
        Entities.Grass,
        Entities.Grass,
        Entities.Grass,
        Entities.Grass,
        Entities.Grass,
        Entities.Grass,
        Entities.Grass,
        Entities.Grass,
    ]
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
                spawn_drone(plant_row, plant_order[batch * 8 + i])
                move(South)
            while num_drones() > 8:
                print("waiting")
        if num_items(Items.Carrot) > until:
            return
        unlock(Unlocks.Grass)
        unlock(Unlocks.Carrots)
        unlock(Unlocks.Trees)
