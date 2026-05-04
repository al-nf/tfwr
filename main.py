from __builtins__ import *
from cactus import cactus
from grass import grass
from gwc import gwc
from pumpkin import pumpkin
from sun import sun
from treasure import treasure
from weird import weird

reset = 0
farm_weird = 0
farm_pumpkins = 0
farm_grass = 1
farm_treasure = 0
farm_cactus = 0
farm_sun = 0
farm_gwc = 0

if reset == 1:
    clear()

if farm_pumpkins == 1:
    while 1:
        pumpkin()
        gwc(10000)
        sun(10000)

if farm_sun == 1:
    while 1:
        sun(1000000000)
        gwc(1000000)

if farm_gwc == 1:
    while 1:
        gwc(1000000000)
        sun(100000)

if farm_grass == 1:
    grass()

if farm_treasure == 1:
    treasure()

if farm_cactus == 1:
    cactus()

if farm_weird == 1:
    weird()
