def on_overlap_tile(sprite, location):
    if info.score() >= 5:
        game.game_over(True)
    else:
        game.splash("You need to collect the 5 items before heading into this door")
scene.on_overlap_tile(SpriteKind.player,
    sprites.dungeon.door_open_south,
    on_overlap_tile)

def on_b_pressed():
    game.show_long_text("Your job is to collect a purple, blue, yellow, pink, and red item somewhere on this map before the time runs out. If you touch any broken tiles, you lose a heart, and once you lose all 3, game over. If you come in contact with a group of bandits (looks like a tile with 4 people), game over. If the timer runs out before you get to the end, game over. The door is the little door thingy with a dark inside. When you touch it without having 5 items, it will display a warning. In the first maze, you need to use the ladders to move between sections. ",
        DialogLayout.FULL)
controller.B.on_event(ControllerButtonEvent.PRESSED, on_b_pressed)

def on_overlap_tile2(sprite2, location2):
    tiles.set_tile_at(location2, sprites.dungeon.dark_ground_center)
    info.change_score_by(1)
scene.on_overlap_tile(SpriteKind.player, sprites.jewels.jewel6, on_overlap_tile2)

def on_overlap_tile3(sprite3, location3):
    tiles.set_tile_at(location3, sprites.dungeon.dark_ground_center)
    game.game_over(False)
scene.on_overlap_tile(SpriteKind.player, sprites.builtin.crowd3, on_overlap_tile3)

def on_countdown_end():
    game.game_over(False)
info.on_countdown_end(on_countdown_end)

def on_overlap_tile4(sprite4, location4):
    tiles.set_tile_at(location4, sprites.dungeon.dark_ground_center)
    info.change_life_by(-1)
scene.on_overlap_tile(SpriteKind.player,
    sprites.dungeon.floor_light1,
    on_overlap_tile4)

def on_overlap_tile5(sprite5, location5):
    tiles.set_tile_at(location5, sprites.dungeon.dark_ground_center)
    info.change_score_by(1)
scene.on_overlap_tile(SpriteKind.player, sprites.jewels.jewel2, on_overlap_tile5)

def on_overlap_tile6(sprite6, location6):
    tiles.set_tile_at(location6, sprites.dungeon.dark_ground_center)
    info.change_score_by(1)
scene.on_overlap_tile(SpriteKind.player, sprites.jewels.jewel4, on_overlap_tile6)

def on_overlap_tile7(sprite7, location7):
    tiles.set_tile_at(location7, sprites.dungeon.dark_ground_center)
    info.change_score_by(1)
scene.on_overlap_tile(SpriteKind.player, sprites.jewels.jewel5, on_overlap_tile7)

def on_overlap_tile8(sprite8, location8):
    if info.score() >= 5:
        scene.set_background_color(10)
        tiles.set_current_tilemap(tilemap("""
            level5
            """))
        tiles.place_on_random_tile(mySprite, sprites.dungeon.dark_ground_center)
        info.stop_countdown()
        info.set_score(0)
        info.set_life(3)
        game.show_long_text("Looks like you beat that maze. Congrats! Now can you do the same thing with this maze before the 30 seconds runs out? Good luck!",
            DialogLayout.BOTTOM)
        info.start_countdown(40)
    else:
        game.splash("You need to collect the 5 items before heading into this door")
scene.on_overlap_tile(SpriteKind.player,
    sprites.dungeon.door_open_north,
    on_overlap_tile8)

def on_overlap_tile9(sprite9, location9):
    tiles.set_tile_at(location9, sprites.dungeon.dark_ground_center)
    info.change_score_by(1)
scene.on_overlap_tile(SpriteKind.player, sprites.jewels.jewel3, on_overlap_tile9)

mySprite: Sprite = None
game.show_long_text("Welcome! In this maze, your goal is to find 5 items, collect them, and reach the end before the time runs out. Can you do this while avoiding the broken walls and the thieves? You get 40 seconds to do this. To view the instructions, Press B. Are you ready?",
    DialogLayout.BOTTOM)
scene.set_background_color(10)
tiles.set_current_tilemap(tilemap("""
    level7
    """))
mySprite = sprites.create(img("""
        . . . . e e e e e e e . . . . .
        . . . . 2 2 2 2 2 2 2 . . . . .
        . . . 2 e e e 4 4 f 4 . . . . .
        . . 2 . e 4 e 4 4 f 4 . . . . .
        . . 2 . e 4 4 4 4 4 4 4 . . . .
        . . . . . e 4 4 4 4 4 . . . . .
        . . . . . . . 4 4 4 . . . . . .
        . . . . 8 2 2 8 8 2 8 . . . . .
        . . . 8 8 2 2 2 2 2 8 8 . . . .
        . . . 8 8 2 2 2 2 2 8 8 . . . .
        . . . 4 4 f f f f f 4 4 . . . .
        . . . . 2 2 2 2 2 2 2 . . . . .
        . . . . 2 2 2 . 2 2 2 . . . . .
        . . . 2 2 2 . . . 2 2 2 . . . .
        . . . f f f . . . f f f . . . .
        . . . . . . . . . . . . . . . .
        """),
    SpriteKind.player)
controller.move_sprite(mySprite)
scene.camera_follow_sprite(mySprite)
tiles.place_on_random_tile(mySprite, sprites.dungeon.dark_ground_center)
info.start_countdown(40)