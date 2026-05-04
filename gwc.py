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
    for i in range(max_drones()):
        spawn_drone(till_row)
        move(South)
    move(North)
    till_row()
    move(South)
    while 1:
        for i in range(max_drones()):
            spawn_drone(plant_row, plant_order[i])
            move(South)
        move(North)
        plant_row(plant_order[max_drones() - 1])
        move(South)
        if num_items(Items.Carrot) > until:
            return
        unlock(Unlocks.Grass)
        unlock(Unlocks.Carrots)
        unlock(Unlocks.Trees)
