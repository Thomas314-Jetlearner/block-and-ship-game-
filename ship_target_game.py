import random
import itertools
import pgzrun


WIDTH = 400
HEIGHT = 400

block_postitions = [
    (350,50),
    (350,350),
    (50,350),
    (50,50)
]

BLOCK_POSTITIONS = itertools.cycle(block_postitions)
block = Actor("block",center = (50,50))
ship = Actor("spaceship", center = (200,200))

def draw():
    screen.clear()
    ship.draw()
    block.draw()


def move_block():
    animate(
        block,
        bounce_end,
        duration = 1,
        pos = next(BLOCK_POSITIONS)
    )
move_block()
clock.schedule_interval(move_block,2)
def next_ship_targets():
    x = random.randint(100,300)
    y = random.randint(100,300)

    ship.target = x,y
    target_angle = ship.angle_to(ship.target)
    

    animate(
        ship,
        angle = target_angle,
        duration = 0.3,
        on_finished = move_ship
    )
def move_ship():
    anim = animate(
        ship,
        tween = "accel_decel",
        pos = ship.target,
        duration = ship.distance_to(ship.target)/200,
        on_finished = next_ship_targets,
    )

next_ship_targets()
pgzrun.go()

