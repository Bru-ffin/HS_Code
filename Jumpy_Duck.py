# Jumpy Duck may NOT be functional due to being written in a different version of cmu graphics. If you want to see the game, please contact me and I can send you the file that it is functional on.
# Made during Sophomore year of high school, this game is a simple side scroller where the user controls a duck and tries to avoid pipes. The user can choose between three different difficulty levels, which change the speed of the pipes. The user's score increases by one each time they successfully pass through a set of pipes, and the game ends when the duck hits a pipe or the ground. The game also keeps track of the user's high score and displays it on the game over screen.
# The game was made using the cmu graphics library, and is meant to be run in a Python environment that supports this library. The code is organized into functions that handle different aspects of the game, such as moving the pipes, checking for collisions, and updating the score. The game also includes a title screen where the user can select their desired difficulty level, and a game over screen that displays the user's final score and high score.
import random
app.background = "skyBlue"
grass = Rect(0,300,400,100, fill="lightGreen")
dirt = Rect(0,330,400,70,fill="saddleBrown")
app.scoreLabel = Label(0, 15,20, size=40)
app.score = 0
app.topHeight = 115
app.bottomHeight = 115
offset = 0
bird = Group(Rect(100,150,40,40,fill="gold",border="black"), Rect(120,150,20,20,fill="white",border="black"),Rect(130,155,5,10))
topPipe = Rect(375,0,50,app.topHeight,fill="green")
topCover = Rect(355,95,90,20,fill="green")
bottomPipe = Rect(375,185,50,app.bottomHeight,fill="green")
bottomCover = Rect(355,185,90,20,fill="green")
pipes = topPipe, topCover, bottomPipe, bottomCover
app.speed = 0
#title screen
titleScreen = Rect(0,0,400,400,fill="skyBlue")
gameTitle = Label("JUMPY DUCK", 200,150, size=50, fill="gold",bold=True)
#game levels
easyButton = Rect(100,190,200,60,fill="darkGreen",border="lightGreen",borderWidth=10)
easyMessage = Label("EASY", 200,220,size=40,fill="lightGreen")
mediumButton = Rect(100,250,200,60,fill="red",border="orange",borderWidth=10)
mediumMessage = Label("MEDIUM", 200,280,size=40,fill="orange")
hardButton = Rect(100,310,200,60,fill="maroon",border="red",borderWidth=10)
hardMessage = Label("HARD", 200,340,size=40,fill="red")
#game over assets
gameOverScreen = Rect(0,0,400,400,fill="darkRed",visible=False)
gameOverMessage = Label("GAME OVER", 200, 100,size=50,fill="orange",bold=True,visible=False)
replayMessage = Label("PLAY AGAIN?",200,280,size=40,fill="yellow",border="lightBlue",visible=False)
finalScore = Label(0,200,215,size=30,fill="yellow",visible=False)
highScoreMessage = Label("HIGH SCORE", 200,157,size=40,fill="yellow",visible=False)
#stores the user's score
scoresList = []
app.topScore = 0
#continously runs code
def onStep():
    pipeMover()
    pipeCollision()
#checks for clicks from user
def onMousePress(mouseX, mouseY):
    #easy level
    if(easyButton.contains(mouseX,mouseY) and easyButton.visible == True):
        titleScreen.visible = False
        gameTitle.visible = False
        easyButton.visible = False
        easyMessage.visible = False
        mediumButton.visible = False
        mediumMessage.visible = False
        hardButton.visible = False
        hardMessage.visible = False
        app.speed = 3
        app.lastSpeed = 3
    #medium level
    if(mediumButton.contains(mouseX,mouseY) and mediumButton.visible == True):
        titleScreen.visible = False
        gameTitle.visible = False
        easyButton.visible = False
        easyMessage.visible = False
        mediumButton.visible = False
        mediumMessage.visible = False
        hardButton.visible = False
        hardMessage.visible = False
        app.speed = 5
        app.lastSpeed = 5
    #hard level
    if(hardButton.contains(mouseX,mouseY) and hardButton.visible == True):
        titleScreen.visible = False
        gameTitle.visible = False
        easyButton.visible = False
        easyMessage.visible = False
        mediumButton.visible = False
        mediumMessage.visible = False
        hardButton.visible = False
        hardMessage.visible = False
        app.speed = 8
        app.lastSpeed = 8
    if(replayMessage.contains(mouseX,mouseY) and replayMessage.visible == True):
        gameOverScreen.visible = False
        gameOverMessage.visible = False
        replayMessage.visible = False
        finalScore.visible=False
        highScoreMessage.visible=False
        app.score = 0
        app.scoreLabel.value = app.score
        app.speed = app.lastSpeed
#moves the pipes up and down by a random amount
def staggerPipes(offset):
    topPipe.centerY = 57.5 + offset
    topCover.centerY = 105 + offset
    bottomPipe.top = topPipe.bottom + 70 
    bottomCover.centerY = 195 + offset
    #bottomPipe.height = 300 - bottomPipe.top
    topPipe.top = 0
    topPipe.height = topCover.bottom
    bottomPipe.top = bottomCover.top
    bottomPipe.height = 300 - bottomPipe.top
#moves the pipes side to side based on speed setting
def pipeMover():
    if(bottomCover.right <=  0):
        topPipe.centerX = 400
        topCover.centerX = 400
        bottomPipe.centerX = 400
        bottomCover.centerX = 400
        app.offset = random.randint(-95,95)
        staggerPipes(app.offset)
        increaseScore()
    topPipe.centerX -= app.speed
    topCover.centerX -= app.speed
    bottomPipe.centerX -= app.speed
    bottomCover.centerX -= app.speed
#the duck hits a pipe and loses the game
def pipeCollision():
    if(bird.top == 0 or topPipe.hitsShape(bird) or topCover.hitsShape(bird) or bottomPipe.hitsShape(bird) or bottomCover.hitsShape(bird) or grass.hitsShape(bird)):
        gameOver()
#increases the user's score
def increaseScore():
        app.score += 1
        app.scoreLabel.value = app.score
#checks for keyboard input from the user
def onKeyHold(keys):
    if("up" in keys or "w" in keys):
        bird.centerY -= 5
    if("down" in keys or "s" in keys):
        bird.centerY += 5
#checks if the user has reached a high score
def highScore(scores):
    if(len(scores) == 0):
        raise ValueError("Array cannot be blank")
    for score in scores:
        if(score > app.topScore):
            app.topScore = score
            highScoreMessage.visible = True
#resets the game once it is over
def gameOver():
    bird.centerY = 170
    app.speed = 0
    topPipe.centerX = 400
    topCover.centerX = 400
    bottomPipe.centerX = 400
    bottomCover.centerX = 400
    finalScore.value = app.score
    scoresList.append(app.score)
    initializeEndScreen()
#displays the game over screen
def initializeEndScreen():
    gameOverScreen.visible = True
    gameOverMessage.visible = True
    replayMessage.visible = True
    finalScore.visible=True
    highScore(scoresList)