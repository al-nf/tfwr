from __builtins__ import *

right_of = {North: East, East: South, South: West, West: North}
left_of = {North: West, West: South, South: East, East: North}
opposite_of = {North: South, South: North, East: West, West: East}


def treasure():
    n = get_world_size()
    clear()
    while get_pos_y() != n - 1:
        move(South)

    def drone_task():
        move_dir = South
        while 1:
            if get_entity_type() == Entities.Treasure:
                harvest()
                plant(Entities.Bush)
                substance = n * 2 ** (num_unlocked(Unlocks.Mazes) - 1)
                use_item(Items.Weird_Substance, substance)
            if can_move(right_of[move_dir]):
                move(right_of[move_dir])
                move_dir = right_of[move_dir]
            elif can_move(move_dir):
                move(move_dir)
            elif can_move(left_of[move_dir]):
                move(left_of[move_dir])
                move_dir = left_of[move_dir]
            elif can_move(opposite_of[move_dir]):
                move(opposite_of[move_dir])
                move_dir = opposite_of[move_dir]

    for i in range(max_drones()):
        spawn_drone(drone_task)

    plant(Entities.Bush)
    substance = n * 2 ** (num_unlocked(Unlocks.Mazes) - 1)
    use_item(Items.Weird_Substance, substance)

    drone_task()
