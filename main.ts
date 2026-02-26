scene.onOverlapTile(SpriteKind.Player, sprites.dungeon.doorOpenSouth, function (sprite, location) {
    if (info.score() >= 5) {
        game.gameOver(true)
    } else {
        game.splash("You need to collect the 5 items before heading into this door")
    }
})
controller.B.onEvent(ControllerButtonEvent.Pressed, function () {
    game.showLongText("Your job is to collect a purple, blue, yellow, pink, and red item somewhere on this map before the time runs out. If you touch any broken tiles, you lose a heart, and once you lose all 3, game over. If you come in contact with a group of bandits (looks like a tile with 4 people), game over. If the timer runs out before you get to the end, game over. The door is the little door thingy with a dark inside. When you touch it without having 5 items, it will display a warning. In the first maze, you need to use the ladders to move between sections. ", DialogLayout.Full)
})
scene.onOverlapTile(SpriteKind.Player, sprites.jewels.jewel6, function (sprite, location) {
    tiles.setTileAt(location, sprites.dungeon.darkGroundCenter)
    info.changeScoreBy(1)
})
scene.onOverlapTile(SpriteKind.Player, sprites.builtin.crowd3, function (sprite, location) {
    tiles.setTileAt(location, sprites.dungeon.darkGroundCenter)
    game.gameOver(false)
})
info.onCountdownEnd(function () {
    game.gameOver(false)
})
scene.onOverlapTile(SpriteKind.Player, sprites.dungeon.floorLight1, function (sprite, location) {
    tiles.setTileAt(location, sprites.dungeon.darkGroundCenter)
    info.changeLifeBy(-1)
})
scene.onOverlapTile(SpriteKind.Player, sprites.jewels.jewel2, function (sprite, location) {
    tiles.setTileAt(location, sprites.dungeon.darkGroundCenter)
    info.changeScoreBy(1)
})
scene.onOverlapTile(SpriteKind.Player, sprites.jewels.jewel4, function (sprite, location) {
    tiles.setTileAt(location, sprites.dungeon.darkGroundCenter)
    info.changeScoreBy(1)
})
scene.onOverlapTile(SpriteKind.Player, sprites.jewels.jewel5, function (sprite, location) {
    tiles.setTileAt(location, sprites.dungeon.darkGroundCenter)
    info.changeScoreBy(1)
})
scene.onOverlapTile(SpriteKind.Player, sprites.dungeon.doorOpenNorth, function (sprite, location) {
    if (info.score() >= 5) {
        scene.setBackgroundColor(10)
        tiles.setCurrentTilemap(tilemap`level5`)
        tiles.placeOnRandomTile(mySprite, sprites.dungeon.darkGroundCenter)
        info.stopCountdown()
        info.setScore(0)
        info.setLife(3)
        game.showLongText("Looks like you beat that maze. Congrats! Now can you do the same thing with this maze before the 30 seconds runs out? Good luck!", DialogLayout.Bottom)
        info.startCountdown(45)
    } else {
        game.splash("You need to collect the 5 items before heading into this door")
    }
})
scene.onOverlapTile(SpriteKind.Player, sprites.jewels.jewel3, function (sprite, location) {
    tiles.setTileAt(location, sprites.dungeon.darkGroundCenter)
    info.changeScoreBy(1)
})
let mySprite: Sprite = null
game.showLongText("Welcome! In this maze, your goal is to find 5 items, collect them, and reach the end before the time runs out. Can you do this while avoiding the broken walls and the thieves? You get 40 seconds to do this. To view the instructions, Press B. Are you ready?", DialogLayout.Center)
scene.setBackgroundColor(10)
tiles.setCurrentTilemap(tilemap`level7`)
mySprite = sprites.create(img`
    ........................
    ........................
    ........................
    ........................
    ..........ffff..........
    ........fff22fff........
    .......fff2222fff.......
    ......fffeeeeeefff......
    ......ffe222222eef......
    ......fe2ffffff2ef......
    ......ffffeeeeffff......
    .....ffefbf44fbfeff.....
    .....fee41fddf14eef.....
    ......ffffdddddeef......
    .....fddddf444eef.......
    .....fbbbbf2222f4e......
    .....fbbbbf2222fd4......
    ......fccf45544f44......
    .......ffffffff.........
    .........ff..ff.........
    ........................
    ........................
    ........................
    ........................
    `, SpriteKind.Player)
controller.moveSprite(mySprite, 100, 100)
scene.cameraFollowSprite(mySprite)
tiles.placeOnRandomTile(mySprite, sprites.dungeon.darkGroundCenter)
info.startCountdown(40)
