import pygame
import random
pygame.init()


clock = pygame.time.Clock()

(width, height) = (1920,1080)

#Create a surface to display the game
screen = pygame.display.set_mode ((width, height))

#Change the name of the game window
pygame.display.set_caption('Duskhelm')

#Background image, must be same size as screen
startBackground = pygame.image.load("Gamefiles/Background.png")

#Game images, must be loaded outside of a loop
titleLogo = pygame.image.load("Gamefiles/Title-logo.png")
textLogo = pygame.image.load("Gamefiles/Text-logo.png")
knightLogo = pygame.image.load("Gamefiles/Knight-icon.png")
scavengerLogo = pygame.image.load("Gamefiles/Scavenger-icon.png")
mageLogo = pygame.image.load("Gamefiles/Mage-icon.png")


startMenu = True
startSelect = False
newGame = False
loadGame = False
gameloop = False
goBackLoop = True
chooseSaveSlot = False
chooseSaveLoaded = False
chooseClass = False
chooseAttributes = False

gameOver = False

#TEMPORARY START MENU SKIPPER
#gameloop = True
#goBackLoop = False

def render(text,size):
    gameText = pygame.font.SysFont("megamaxjonathantoo", size)
    return gameText.render(str(text), False, (255, 255, 255))

def damageRender(amount,colour):
    gameText = pygame.font.SysFont("megamaxjonathantoo", 40)
    return gameText.render(str(amount), False, colour)

def controlsScreen():
    wait = True
    loop = True
    controlsImage = pygame.image.load("Gamefiles/Controls.png")
    screen.blit(controlsImage,(0,0))
    pygame.display.flip()
    while loop == True:
        keys = pygame.key.get_pressed()
        for event in pygame.event.get():
            if event.type == pygame.QUIT or keys[pygame.K_SPACE] or keys[pygame.K_ESCAPE] or keys[pygame.K_RETURN]:
                if wait == False:
                    loop = False
                wait = True
            else:
                wait = False
        clock.tick(60)
        


while goBackLoop == True:
    #This should return the user to the previous game loop within this larger goBackLoop if the back button is pressed.
    goBackLoop = False

    startText = render("PRESS SPACE KEY TO START",80)
    while startMenu:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                startMenu = False
        clock.tick(60)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            startMenu = False
            startSelect = True
        if keys[pygame.K_ESCAPE]:
            break
        screen.blits([(startBackground,(0,0)),(titleLogo,(320,200)),(startText,(300,900))])
        pygame.display.flip()

    #List of menu buttons that can be selected
    newGameButton = render("NEW GAME", 100)
    loadGameButton = render("LOAD GAME",100)
    controlsButton = render("CONTROLS",100)
    backButton = render("< BACK",100)
    menuSelection = [newGameButton,loadGameButton,controlsButton,backButton]
    #n is the currently selected menu button, which is null before the arrow keys are used
    n = -1

    
    while startSelect:
        wait = False
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                startSelect = False
        clock.tick(60)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_ESCAPE]:
            break
        #Select menu option with arrow/WASD keys
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            if n < 3:
                n = n + 1
                wait = True
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            if n > 0:
                n = n - 1
                wait = True
            elif n == -1:
                n = 0
        #Set_alpha function changes transparency of the buttons, so the selected one stands out
        for i in range (4):
            if i !=n or n == -1:
                menuSelection[i].set_alpha(100)
        if n != -1:
            menuSelection[n].set_alpha(255)
            
        screen.blits([(startBackground,(0,0)),(textLogo,(10,10)),(newGameButton,(50,300)),(loadGameButton,(50,500)),(controlsButton,(50,700)),(backButton,(10,950))])
        pygame.display.flip()
        #Menu option select
        if n != -1:
            if keys[pygame.K_SPACE] or keys[pygame.K_RETURN]:
                if menuSelection[n] == newGameButton:
                    newGame = True
                    chooseSaveSlot = True
                    startSelect = False
                elif menuSelection[n] == loadGameButton:
                    loadGame = True
                    chooseSaveLoaded = True
                    startSelect = False
                elif menuSelection[n] == controlsButton:
                    controlsScreen()
                    wait = True
                elif menuSelection[n] == backButton:
                    goBackLoop = True
                    startMenu = True
                    startSelect = False
                    wait = True
        if wait == True:
            pygame.time.wait(300)
            
    #Adds a game font 

    
    if newGame == True:

        save1Button = render('Save 1', 100)
        save2Button = render('Save 2', 100)
        save3Button = render('Save 3', 100)
        saveslots = [save1Button,save2Button,save3Button,backButton]
        n=-1

        #Choose slot to save game in
        chooseSavesText = render('Choose save slot:',100)
        while chooseSaveSlot:
            wait = False
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    chooseSaveSlot = False
            clock.tick(60)
            keys = pygame.key.get_pressed()
            if keys[pygame.K_ESCAPE]:
                break
            if keys[pygame.K_s] or keys[pygame.K_DOWN]:
                if n < 3:
                    n = n + 1
                    wait = True
            if keys[pygame.K_w] or keys[pygame.K_UP]:
                if n > 0:
                    n = n - 1
                    wait = True
                elif n == -1:
                    n = 1
            for i in range (4):
                if i !=n or n == -1:
                    saveslots[i].set_alpha(100)
            if n != -1:
                saveslots[n].set_alpha(255)

            screen.fill((0,0,20,50))
            screen.blit(chooseSavesText,(50,100))
            screen.blit(save1Button,(600,400))
            screen.blit(save2Button,(600,600))
            screen.blit(save3Button,(600,800))
            screen.blit(backButton,(10, 950))
            pygame.display.flip()
            if n != -1:
                if keys[pygame.K_SPACE] or keys[pygame.K_RETURN]:
                    if n==0:
                        save = "Savefiles/Save1.txt"
                        chooseSaveSlot = False
                        wait = True
                        chooseClass = True
                    elif n==1:
                        save = "Savefiles/Save2.txt"
                        chooseSaveSlot = False
                        wait = True
                        chooseClass = True
                    elif n==2:
                        save = "Savefiles/Save3.txt"
                        chooseSaveSlot = False
                        wait = True
                        chooseClass = True
                    elif n==3:
                        goBackLoop = True
                        startSelect = True
                        chooseSaveSlot = False
                        wait = True
            if wait == True:
                pygame.time.wait(300) 

        n=-1
        classChoices = [knightLogo,scavengerLogo,mageLogo,backButton]
        
        #Choose one of three classes
        chooseClassText = render('CHOOSE YOUR CLASS:', 100)
        while chooseClass:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    chooseClass = False
            keys = pygame.key.get_pressed()
            clock.tick(60)
            if keys[pygame.K_ESCAPE]:
                break
            if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
                if n < 2:
                    n = n + 1
                    wait = True
            if keys[pygame.K_a] or keys[pygame.K_LEFT]:
                if n > 0:
                    n = n - 1
                    wait = True
                elif n == -1:
                    n = 1
            if keys[pygame.K_s] or keys[pygame.K_DOWN]:
                n = 3
            if keys[pygame.K_w] or keys[pygame.K_UP]:
                n=0
            for i in range (4):
                if i !=n or n == -1:
                    classChoices[i].set_alpha(100)
            if n != -1:
                classChoices[n].set_alpha(255)
            
            screen.fill((0,0,20,50))
            screen.blit(chooseClassText,(50,50))
            screen.blit(knightLogo,(200,300))
            screen.blit(scavengerLogo,(600,300))
            screen.blit(mageLogo,(1000,300))
            screen.blit(backButton,(10,950))
            pygame.display.flip()
            if n != -1:
                if keys[pygame.K_SPACE] or keys[pygame.K_RETURN]:
                    if n == 0:
                        charClass = "Knight"
                        chooseAttributes = True
                        chooseClass = False
                    elif n == 1:
                        charClass = "Scavenger"
                        chooseAttributes = True
                        chooseClass = False
                    elif n == 2:
                        charClass = "Mage"
                        chooseAttributes = True
                        chooseClass = False
                    elif n == 3:
                        goBackLoop = True
                        chooseSaveSlot = True
                        chooseClass = False
            if wait == True:
                pygame.time.wait(200)

        if chooseAttributes == True:
            if charClass == "Knight":
                attributes = [8,5,2,2,7,6]
            if charClass == "Scavenger":
                attributes = [4,8,7,3,5,3]
            if charClass == "Mage":
                attributes = [1,7,6,9,2,5]
            strength = attributes[0]
            aim = attributes[1]
            speed = attributes[2]
            mana = attributes[3]
            health = attributes[4]
            charisma = attributes[5]
            chooseAttributes = False
            gameloop = True

        newGame = False
            

    elif loadGame == True:
        save1Button = render('Save 1', 100)
        save2Button = render('Save 2', 100)
        save3Button = render('Save 3', 100)
        saveslots = [save1Button,save2Button,save3Button,backButton]
        n=-1

        #Choose slot to load save from
        chooseSavesText = render('Choose save slot:',100)
        while chooseSaveLoaded:
            wait = False
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    chooseSaveLoaded = False
            clock.tick(60)
            keys = pygame.key.get_pressed()
            if keys[pygame.K_ESCAPE]:
                break
            if keys[pygame.K_s] or keys[pygame.K_DOWN]:
                if n < 3:
                    n = n + 1
                    wait = True
            if keys[pygame.K_w] or keys[pygame.K_UP]:
                if n > 0:
                    n = n - 1
                    wait = True
                elif n == -1:
                    n = 1
            for i in range (4):
                if i !=n or n == -1:
                    saveslots[i].set_alpha(100)
            if n != -1:
                saveslots[n].set_alpha(255)

            screen.fill((0,0,20,50))
            screen.blit(chooseSavesText,(50,100))
            screen.blit(save1Button,(600,400))
            screen.blit(save2Button,(600,600))
            screen.blit(save3Button,(600,800))
            screen.blit(backButton,(10, 950))
            pygame.display.flip()
            if n != -1:
                if keys[pygame.K_SPACE] or keys[pygame.K_RETURN]:
                    if n==0:
                        save = "Savefiles/Save1.txt"
                        chooseSaveLoaded = False
                        wait = True
                        gameloop = True
                    elif n==1:
                        save = "Savefiles/Save2.txt"
                        chooseSaveLoaded = False
                        wait = True
                        gameloop = True
                    elif n==2:
                        save = "Savefiles/Save3.txt"
                        chooseSaveLoaded = False
                        wait = True
                        chooseClass = True
                    elif n==3:
                        goBackLoop = True
                        startSelect = True
                        loadGame = False
                        chooseSaveLoaded = False
                        wait = True
            if wait == True:
                pygame.time.wait(300) 

upperClosed = pygame.image.load("Gamefiles/Upper-corridor-closed.png")
upperOpen = pygame.image.load("Gamefiles/Upper-corridor-open.png")
spritesheet = pygame.image.load("Gamefiles/Character-spritesheet.png")

blueKey = pygame.image.load("Gamefiles/Blue-key.png")

(playerPosx,playerPosy) = (500,400)

mapRooms = [['RoomName','imageFile','playerScale',[['doorwaysUp'],['doorwaysLeft'],['doorwaysDown'],['doorwaysRight']]],
            ["Balcony","Gamefiles/Balcony",2,[[],[0,2,(1919,467)],[],[]]],
            ["Upper Corridor","Gamefiles/Upper-corridor-closed",1.25,[[1325,6,(840,1079),960,5,(840,1079),590,4,(840,1079),0,3,(840,1079)],[0,7,(1455,790)],[],[0,1,(312,400)]]],
            ["King's room","Gamefiles/Kings-room",2.5,[[],[],[0,2,(360,230)],[]]],
            ["Guards' quarters","Gamefiles/Guards-room",2,[[],[],[0,2,(705,230)],[]]],
            ["Child's room","Gamefiles/Kids-room",2.5,[[],[],[0,2,(1080,230)],[]]],
            ["Queen's room","Gamefiles/Queens-room",2.5,[[],[],[0,2,(1435,230)],[]]],
            ["Library","Gamefiles/Library",1,[[],[],[0,8,(610,0)],[0,2,(1,467)]]],
            ["Staircase","Gamefiles/Staircase",2.5,[[950,9,(650,1079),0,7,(630,1079)],[],[],[]]],
            ["Enterance hall","Gamefiles/Enterance-hall",1.5,[[],[],[0,8,(1100,0)],[]]],
            ]

def getSpriteFrame(sheet, framex, framey, width, height, scale, flip):
    image = pygame.Surface((width, height)).convert_alpha()
    image.blit (sheet,(0,0),(framex, framey, width, height))
    image = pygame.transform.scale(image, (width*scale, height*scale,))
    image = pygame.transform.flip(image, flip, False)
    image.set_colorkey((0,0,0))

    return image

(spriteFrame, orientation) = (0,0)
frameWait = 0
spriteFlip = False
buttoncooldown = False
currentRoom = 1
roomNameFade = 0
playerSpeed = 0
buttonPressable = True
keysFound = 0
blueKeyFade = 0
savePoint = False
bossesDefeated = 0

level = 1
XP = 0


buttonOrder = [0,0,0,0]
def buttonAdd(buttonOrder,currentRoom):
    for i in range (3):
        buttonOrder[i] = buttonOrder[i+1]
    buttonOrder[3] = currentRoom
buttonInput = False


def levelUp(level,maxHP,maxMP,currentHP,currentMP,health,mana,XP):
    XP = XP-level
    level = level + 1
    temp = maxHP - currentHP
    maxHP = 5 + level*health
    currentHP = maxHP - temp
    temp = maxMP - currentMP
    maxMP = 5 + level*mana
    currentMP = maxMP - temp
    return (level,maxHP,maxMP,currentHP,currentMP,health,mana,XP)

#Increase one attribute by one
def increaseAttribute(strength,aim,speed,health,mana,charisma,gameloop):
    wait = True
    attributes = [strength,aim,speed,health,mana,charisma]
    attributeNames = ["strength","aim","speed","health","mana","charisma"]
    attributeText = []
    n = 0
    while True:
        if attributes[n] == 15:
            attributes.pop(n)
            attributeNames.pop(n)
        else:
            n=n+1
        if n == len(attributes):
            break
    choiceText = render("Choose attibute to increase:",90)
    for i in range (len(attributeNames)):
        attributeText.append(render(attributeNames[i],80))
    loop = True
    if attributeText == []:
        loop = False
    n = -1
    while loop:
        screen.fill((0,0,20,50))
        screen.blit(choiceText,(10,10))
        keys = pygame.key.get_pressed()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                loop = False
                gameloop = False
        clock.tick(60)
        if keys[pygame.K_ESCAPE]:
            break
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            if (wait == False) and (n < len(attributes)-1):
                n = n+1
                wait = True
        elif keys[pygame.K_w] or keys[pygame.K_UP]:
            if (wait == False) and (n > 0):
                n = n-1
                wait = True
        else:
            wait = False

        for i in range (len(attributes)):
            if i !=n or n == -1:
                attributeText[i].set_alpha(100)
            else:
                attributeText[i].set_alpha(255)
            screen.blit(attributeText[i],(10,(140+100*i)))
        if (keys[pygame.K_RETURN] or keys[pygame.K_SPACE]):
            if (n != -1) and (wait == False):
                if attributeNames[n] == "strength":
                    strength = strength + 1
                elif attributeNames[n] == "aim":
                    aim = aim + 1
                elif attributeNames[n] == "speed":
                    speed = speed + 1
                elif attributeNames[n] == "health":
                    health = health + 1
                elif attributeNames[n] == "mana":
                    mana = mana + 1
                elif attributeNames[n] == "charisma":
                    charisma = charisma + 1
                loop = False
            wait = True
        pygame.display.flip()
    return (strength,aim,speed,health,mana,charisma,gameloop)
        
class Enemy:
    def __init__(self,number,enemyTypes,xPos,yPos,scale,playerLevel):
        self.image = pygame.image.load(enemyTypes[number][1])
        self.width = self.image.get_width()
        self.height = self.image.get_height()
        self.image =pygame.transform.scale(self.image, (self.width*scale, self.height*scale))
        self.mask = pygame.mask.from_surface(self.image)
        self.speed = enemyTypes[number][4]
        self.xPos = xPos
        self.yPos = yPos
        self.enemyType = number
        self.HP = enemyTypes[number][5] + playerLevel
        self.maxHP = self.HP
    def getPlayer(self,playerPosx,playerPosy,roomCollisions,mapPosx,mapPosy):
        if self.xPos > playerPosx:
            if self.mask.overlap_area(roomCollisions, (mapPosx-(self.xPos - self.speed),mapPosy-self.yPos)) == 0:
                self.xPos = self.xPos - self.speed
        if self.xPos < playerPosx:
            if self.mask.overlap_area(roomCollisions, (mapPosx-(self.xPos + self.speed),mapPosy-self.yPos)) == 0:
                self.xPos = self.xPos + self.speed
        if self.yPos > playerPosy:
            if self.mask.overlap_area(roomCollisions, (mapPosx-self.xPos,mapPosy-(self.yPos - self.speed))) == 0:
                self.yPos = self.yPos - self.speed
        if self.yPos < playerPosy:
            if self.mask.overlap_area(roomCollisions, (mapPosx-self.xPos,mapPosy-(self.yPos + self.speed))) == 0:
                self.yPos = self.yPos + self.speed

class NPC:
    def __init__(self,name,spriteSheet,dialogue,xPos,yPos):
        self.spriteSheet = pygame.image.load(spriteSheet)
        self.name = name
        self.dialogue = dialogue
        self.xPos =xPos
        self.yPos = yPos
    def facePlayer(self,playerPosX,playerPosY,scale):
        flip = False
        size = 80*scale
        if (playerPosX > self.xPos + size) or (playerPosX < self.xPos-size):
            if playerPosX < self.xPos:
                flip=True
            else:
                flip = False
            if playerPosY < self.yPos - size:
                rotationFrame = 3
            elif playerPosY > self.yPos + size:
                rotationFrame = 1
            else:
                rotationFrame = 2
        else:
            if playerPosY > self.yPos-size:
                rotationFrame = 0
            else:
                rotationFrame = 4
        spriteImage = getSpriteFrame(self.spriteSheet, 0, rotationFrame*100, 100, 100, scale, flip)
        screen.blit(spriteImage,(self.xPos,self.yPos))
    def dialoguePossible(self,playerPosX,playerPosY,scale):
        size = 100*scale
        if not((playerPosX > self.xPos + size) or (playerPosX < self.xPos-size)) and not ((playerPosY > self.yPos + size) or (playerPosY < self.yPos-size)):
            return True
        else:
            return False
    def randomDialogue(self):
        ePressed = True
        dialogueNumber = random.randint(1,len(self.dialogue)) - 1
        if self.dialogue[0] == "Hello, pleased to meet you!":
            dialogueNumber = 0
            text = render(self.dialogue[dialogueNumber],50)
            self.dialogue.pop(0)
        else:
            text = render(self.dialogue[dialogueNumber],50)
        textBox = pygame.Rect(20,960,1880,100)
        pygame.draw.rect(screen,(0,0,30),textBox, border_radius=15)
        pygame.draw.rect(screen,(255,255,255),textBox,width=5, border_radius=15)
        
        screen.blit(text,(45,985))
        name = render(self.name,80)
        screen.blit(name,(40,880))
        pygame.display.flip()
        while True:
            keys = pygame.key.get_pressed()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    break
            if keys[pygame.K_e] or keys[pygame.K_SPACE] or keys[pygame.K_RETURN]:
                if ePressed == False:
                    break
            else:
                ePressed = False
            clock.tick(30)
        return True
            
            


guard = NPC("guard","Gamefiles/Guard-sprite.png",["Hello, pleased to meet you!","I am the only guard alive to defend this fortress.", "HONOR TO THE KING!!!","I can't get through that locked door out there...", "Have you noticed the buttons in the bedrooms?", "This fortress is full of traps and puzzles!"],1000,250)
saveBeacon = NPC("Save point","Gamefiles/Save-beacon.png",["Game saved, character fully healed"],860,440)
        
            
enemies = []
enemyTypes = [["Name","Image","DamageRange","Defence","Speed","Health","Rooms","challengeLevel","hitChance"],
              ["Skeleton", "Gamefiles/Skeleton.png", (0,3),15, 3, 15, [3,5,6], 1,0.6],
              ["Slime","Gamefiles/Slime.png", (1,5),20, 5, 30, [3,5,6], 5,0.7],
              ["Slime king","Gamefiles/Slime-king.png",(1,20),35,5,100,[],1,0.6]]

def spawnEnemies(level,enemies,enemyTypes):
    challengeTotal = level
    enemies = []
    possibleEnemies = []
    for i in range (1,(len(enemyTypes)-1)):
        if enemyTypes[i][7] <= challengeTotal:
            for j in range (len(enemyTypes[i][6])):
                if enemyTypes[i][6][j] == currentRoom:
                    possibleEnemies.append((i,enemyTypes[i][7]))
    while challengeTotal > 0 and possibleEnemies != []:
        enemyRandomiser = random.randint(0,len(possibleEnemies)-1)
        if possibleEnemies[enemyRandomiser][1] <= challengeTotal:
            enemies.append(possibleEnemies[enemyRandomiser][0])
            challengeTotal = challengeTotal - possibleEnemies[enemyRandomiser][1]
    return enemies

menuOptions = [["Attacks","Punch"],
               ["Spells","Full heal"],
               ["Items"]]

def menuChoices(choiceArray,currentColumn,currentRow):
    choices = []
    for i in range(3):
        for j in range(len(choiceArray[i])):
            choices.append(render(choiceArray[i][j],30))
            if (i == currentColumn and j == currentRow) or j == 0:
                choices[-1].set_alpha(255)
            else:
                choices[-1].set_alpha(100)
            screen.blit(choices[-1],(900+(i*333),760+(40*j)))

def addToMenu(menuOptions,option,row):
    found = False
    for n in range (len(menuOptions[row])):
        if menuOptions[row][n] == option:
            found = True
    if found == False:
        menuOptions[row].append(option)

def meleeHit(enemyDefence,playerAim):
    hit = False
    criticalHit = False
    hitChance = random.randint(0,100)
    if hitChance > enemyDefence:
        hit = True
        if hitChance >= 100 - playerAim:
            criticalHit = True
    return (hit,criticalHit)
def rangedHit(enemyDefence,playerAim,enemySpeed,playerSpeed):
    hit = False
    criticalHit = False
    hitChance = random.randint(0,100)
    if hitChance > enemyDefence+enemySpeed:
        hit = True
        if hitChance >= 100 - playerAim - playerSpeed:
            criticalHit = True
    return (hit,criticalHit)

def castSpell(MPcost,currentMP,damageRange,targetHP,colour,criticalHit):  
    if MPcost <= currentMP:
        currentMP = currentMP - MPcost
        damage = random.randint(damageRange[0],damageRange[1])
        screen.blit(damageRender(damage,colour),(1200,400))
        targetHP = targetHP - damage
        return (currentMP,targetHP,False)
    else:
        screen.blit(damageRender("not enough mana!",'magenta'),(1200,400))
        return (currentMP,targetHP,True)

def healingSpell(maxHP,currentHP,currentMP,level,criticalHit):
    HPdifference = maxHP - currentHP
    if criticalHit:
        currentHP = currentHP + HPdifference//2
    if currentMP >= HPdifference:
        currentHP = maxHP
        screen.blit(damageRender(HPdifference,'green3'),(350,800))
        currentMP = currentMP - HPdifference
    else:
        currentHP = currentHP + currentMP
        screen.blit(damageRender(currentMP,'green3'),(350,800))
        currentMP = 0
    return(currentMP,currentHP,False)

#HP and MP bars
def drawPointBars(maxHP,currentHP,maxMP,currentMP):
    maxHPbar = pygame.Rect(10,10,400,40)
    currentHPbar = pygame.Rect(10,10,400*(currentHP/maxHP),40)
    pygame.draw.rect(screen,(20,40,20),maxHPbar)
    pygame.draw.rect(screen,(0,200,0),currentHPbar)
    maxMPbar = pygame.Rect(10,60,400,40)
    currentMPbar = pygame.Rect(10,60,400*(currentMP/maxMP),40)
    pygame.draw.rect(screen,(40,20,40),maxMPbar)
    pygame.draw.rect(screen,(200,0,200),currentMPbar)
    HPcounter = render(str(currentHP)+" <"+str(maxHP)+">",40)
    HPtext = render("HP",40)
    MPcounter = render(str(currentMP)+" <"+str(maxMP)+">",40)
    MPtext = render("MP",40)
    screen.blits([(HPcounter, (20,10)),(HPtext,(420,10)),(MPcounter, (20,60)),(MPtext,(420,60))])

def drawEnemyHP(currentHP,maxHP):
    maxHPbar = pygame.Rect(1320,70,400,40)
    pygame.draw.rect(screen,(40,20,20),maxHPbar)
    if currentHP > 0:
        currentHPbar = pygame.Rect(1320,70,400*(currentHP/maxHP),40)
        pygame.draw.rect(screen,(200,0,0),currentHPbar)





if loadGame == True and gameloop == True:
    saveFile = open(save,"r")
    numClass = int(saveFile.readline())
    if numClass == 1:
        charClass = "Knight"
    elif numClass == 2:
        charClass = "Scavenger"
    else:
        charClass = "Mage"
    level = int(saveFile.readline())
    XP = int(saveFile.readline())
    strength = int(saveFile.readline())
    aim = int(saveFile.readline())
    speed = int(saveFile.readline())
    mana = int(saveFile.readline())
    health = int(saveFile.readline())
    charisma = int(saveFile.readline())
    currentRoom = int(saveFile.readline())
    playerPosx = float(saveFile.readline())
    playerPosy = float(saveFile.readline())
    keysFound = int(saveFile.readline())
    bossesDefeated = int(saveFile.readline())
    saveFile.close()

if gameloop == True:
    maxHP = 5+level*health
    currentHP = maxHP
    maxMP = 5+level*mana
    currentMP = maxMP
        
    #Class-exclusive battle options
    if charClass == "Knight":
        addToMenu(menuOptions,"Sword",0)
        addToMenu(menuOptions,"Divine strike",1)
    elif charClass == "Scavenger":
        addToMenu(menuOptions,"Payback",1)
    else:
        addToMenu(menuOptions,"Fireball",1)
        addToMenu(menuOptions,"Snowstorm",1)
        addToMenu(menuOptions,"Electrocute",1)
    if charClass == "Knight" or charClass == "Scavenger":
        addToMenu(menuOptions,"Bow",0)
    if charClass == "Mage" or charClass == "Scavenger":
        addToMenu(menuOptions,"Dagger",0)
    
    

gameMap = pygame.image.load(mapRooms[currentRoom][1]+".png")
collisionFile = pygame.image.load(mapRooms[currentRoom][1]+"-collisions.png")
collisionFile.set_colorkey((255,255,255))
scale = mapRooms[currentRoom][2]
(mapWidth,mapHeight) = (gameMap.get_width(), gameMap.get_height())
(mapPosx,mapPosy) = ((width - mapWidth)/2,(height-mapHeight)/2)
prevRoom = currentRoom

savePoint = True
#---------------------------------------------------------------------------------GAMELOOP---------------------------------------------------------------------------------#
while gameloop:
    if loadGame == True:
        saveFile = open(save,"r")
        numClass = int(saveFile.readline())
        if numClass == 1:
            charClass = "Knight"
        elif numClass == 2:
            charClass = "Scavenger"
        else:
            charClass = "Mage"
        level = int(saveFile.readline())
        XP = int(saveFile.readline())
        strength = int(saveFile.readline())
        aim = int(saveFile.readline())
        speed = int(saveFile.readline())
        mana = int(saveFile.readline())
        health = int(saveFile.readline())
        charisma = int(saveFile.readline())
        currentRoom = int(saveFile.readline())
        playerPosx = float(saveFile.readline())
        playerPosy = float(saveFile.readline())
        keysFound = int(saveFile.readline())
        bossesDefeated = int(saveFile.readline())
        saveFile.close()
        maxHP =5 + level*health
        currentHP = maxHP
        maxMP = 5 + level*mana
        currentMP = maxMP
        loadGame = False
    
    # Display game map on a black background, in the middle of the screen
    screen.fill('black')

    pause = False
    gameOver = False

    firstEsc = True
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gameloop = False
    keys = pygame.key.get_pressed()
    clock.tick(60)
    if keys[pygame.K_ESCAPE] or keys[pygame.K_p]:
        pause = True
    
    #Collisions
    roomCollisions = pygame.mask.from_surface(collisionFile)
    playerMask = pygame.mask.from_surface(getSpriteFrame(spritesheet, 0, 0, 90, 100, scale, False))
    
    # When movement keys pressed, sprite loops through animations 
    if keys[pygame.K_w] or keys[pygame.K_UP] or keys[pygame.K_a] or keys[pygame.K_LEFT] or keys[pygame.K_s] or keys[pygame.K_DOWN] or keys[pygame.K_d] or keys[pygame.K_RIGHT]:
        if ((frameWait*speed) // 20 == 1):
            spriteFrame = spriteFrame + 1
            if spriteFrame > 3:
                spriteFrame = 1
            frameWait = 0
        frameWait = frameWait + 1
    #Returns to idle frame when key is released
    else:
        spriteFrame = 0
        frameWait = 0
   
    
    # Selects the line of animations to pick a frame from and moves the character
    if keys[pygame.K_a] or keys[pygame.K_LEFT]:
        if playerMask.overlap_area(roomCollisions, (mapPosx-(playerPosx - playerSpeed),mapPosy-playerPosy)) ==0:
            playerPosx = playerPosx - playerSpeed
        orientation = 2
        spriteFlip = True
    if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
        if playerMask.overlap_area(roomCollisions, (mapPosx-(playerPosx + playerSpeed),mapPosy-playerPosy)) ==0:
            playerPosx = playerPosx + playerSpeed
        orientation = 2
        spriteFlip = False    
    if keys[pygame.K_w] or keys[pygame.K_UP]:
        if playerMask.overlap_area(roomCollisions, (mapPosx-playerPosx,mapPosy-(playerPosy-playerSpeed))) ==0:
            playerPosy = playerPosy - playerSpeed
        orientation = 4
        spriteFlip = False
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            orientation = 3
            spriteFlip = True
        elif keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            orientation = 3
            spriteFlip = False
    if keys[pygame.K_s] or keys[pygame.K_DOWN]:
        if playerMask.overlap_area(roomCollisions, (mapPosx-playerPosx,mapPosy-(playerPosy+playerSpeed))) == 0:
            playerPosy = playerPosy + playerSpeed
        orientation = 0
        spriteFlip = False
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            orientation = 1
            spriteFlip = True
        elif keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            orientation = 1
            spriteFlip = False

    #If player leaves room boundries, teleports them to appropriate room
    if (playerPosy+(100*scale)) < mapPosy:
        if mapRooms[currentRoom][3][0] != []:
            for i in range ((len(mapRooms[currentRoom][3][0]))//3):
                if playerPosx > mapRooms[currentRoom][3][0][(3*i)]:
                    prevRoom = currentRoom
                    currentRoom = mapRooms[currentRoom][3][0][(3*i)+1]
                    (playerPosx,playerPosy) = mapRooms[prevRoom][3][0][(3*i)+2]
                    break         
    elif playerPosx+(100*scale) < mapPosx:
        if mapRooms[currentRoom][3][1] != [0,0]:
            for i in range ((len(mapRooms[currentRoom][3][1]))//3):
                if playerPosy > mapRooms[currentRoom][3][1][(3*i)]:
                    prevRoom = currentRoom
                    currentRoom = mapRooms[currentRoom][3][1][(3*i)+1]
                    (playerPosx,playerPosy) = mapRooms[prevRoom][3][1][(3*i)+2]
                    break
    elif playerPosy > mapPosy+mapHeight:
        if mapRooms[currentRoom][3][2] != [0,0]:
            for i in range ((len(mapRooms[currentRoom][3][2]))//3):
                if playerPosx > mapRooms[currentRoom][3][2][(3*i)]:
                    prevRoom = currentRoom
                    currentRoom = mapRooms[currentRoom][3][2][(3*i)+1]
                    (playerPosx,playerPosy) = mapRooms[prevRoom][3][2][(3*i)+2]
                    break
    elif playerPosx > mapPosx+mapWidth:
        if mapRooms[currentRoom][3][3] != [0,0]:
            for i in range ((len(mapRooms[currentRoom][3][3]))//3):
                if playerPosy > mapRooms[currentRoom][3][3][(3*i)]:
                    prevRoom = currentRoom
                    currentRoom = mapRooms[currentRoom][3][3][(3*i)+1]
                    (playerPosx,playerPosy) = mapRooms[prevRoom][3][3][(3*i)+2]
                    break
                
    #Loads new room
    if prevRoom != currentRoom:
        gameMap = pygame.image.load(mapRooms[currentRoom][1]+".png")
        collisionFile = pygame.image.load(mapRooms[currentRoom][1]+"-collisions.png")
        collisionFile.set_colorkey((255,255,255))
        roomCollisions = pygame.mask.from_surface(collisionFile)
        scale = mapRooms[currentRoom][2]
        prevRoom = currentRoom
        (mapWidth,mapHeight) = (gameMap.get_width(), gameMap.get_height())
        (mapPosx,mapPosy) = ((width - mapWidth)/2,(height-mapHeight)/2)
        roomNameFade = 0
        enemies = spawnEnemies(level,enemies,enemyTypes)
        if not(enemies == []):
            for i in range (len(enemies)):
                (randPosx,randPosy) = ((mapWidth*(random.random()))+mapPosx,(mapHeight*(random.random()))+mapPosy)
                enemies[i] = Enemy(enemies[i],enemyTypes,randPosx,randPosy,scale,level)
        if currentRoom == 7 and bossesDefeated == 0:
            enemies = []
            enemies.append(Enemy(3,enemyTypes,600,400,scale*1.9,level))
        
            
                
            
            
    #Displays name of room in corner of screen
    roomName = render(mapRooms[currentRoom][0],30)
    if roomNameFade < 255:
        roomName.set_alpha(roomNameFade)
        roomNameFade = roomNameFade + 5
            

        
    # Displays game sprite and sets speed
    sprite = getSpriteFrame(spritesheet, (spriteFrame*100), (orientation*100), 100, 100, scale, spriteFlip)
    playerSpeed = (3+ speed//3)*scale
    
    #Displays game map
    screen.blit(gameMap,(mapPosx,mapPosy))

    #playerRect is used to detect objects near the player
    playerRect = pygame.Rect(playerPosx,playerPosy,100*scale,100*scale)
    #Buttons that, when pressed in the correct order, spawn a key
    if currentRoom == 3:
        if buttonOrder == [5,6,5,3] and keysFound==0:
            if blueKeyFade < 255:
                blueKey.set_alpha(blueKeyFade)
                blueKeyFade = blueKeyFade+5
            screen.blit(blueKey,(1228,50))
            keyRect = (1228,50,160,160)
            if playerRect.colliderect(keyRect):
                keysFound = 1
        button = pygame.Rect(534,131,16,67)
        if playerRect.colliderect(button)and keys[pygame.K_e]:
            pygame.draw.rect(screen,(7,7,11),button)
            if buttonInput == False:
                buttonAdd(buttonOrder,currentRoom)
                buttonInput = True
    elif currentRoom == 5:
        button = pygame.Rect(1286,50,40,16)
        if playerRect.colliderect(button)and keys[pygame.K_e]:
            pygame.draw.rect(screen,(37,11,7),button)
            if buttonInput == False:
                buttonAdd(buttonOrder,currentRoom)
                buttonInput = True
    elif currentRoom == 6:
        button = pygame.Rect(570,51,39,16)
        if playerRect.colliderect(button)and keys[pygame.K_e]:
            pygame.draw.rect(screen,(11,7,7),button)
            if buttonInput == False:
                buttonAdd(buttonOrder,currentRoom)
                buttonInput = True
    elif currentRoom == 4:
        guard.facePlayer(playerPosx,playerPosy,scale)
        if guard.dialoguePossible(playerPosx,playerPosy,scale) and buttonInput == False and keys[pygame.K_e]:
            buttonInput = guard.randomDialogue()
    elif currentRoom == 1 or currentRoom == 9:
        saveBeacon.facePlayer(870,450,scale)
        if saveBeacon.dialoguePossible(playerPosx,playerPosy,scale) and buttonInput == False and keys[pygame.K_e]:
            saveBeacon.facePlayer(4000,4000,scale)
            buttonInput = saveBeacon.randomDialogue()
            savePoint = True
    
                
    if not keys[pygame.K_e]:
        buttonInput = False
    

    #Draws player on screen
    screen.blit(sprite,(playerPosx,playerPosy))

    #Drawing enemies
    if not(enemies == []):
        for i in range (len(enemies)):
            if i < len(enemies):
                if (enemies[i].mask.overlap_area(roomCollisions, (mapPosx-enemies[i].xPos,mapPosy-enemies[i].yPos)) > 0):
                    enemies.pop(i)
                    i = i-1   
        for i in range (len(enemies)):
            if i < len(enemies):
                enemies[i].getPlayer(playerPosx,playerPosy,roomCollisions,mapPosx,mapPosy)
                screen.blit(enemies[i].image,(enemies[i].xPos,enemies[i].yPos))
    
                #Detects when the player touches an enemy and begins a combat loop
                if (enemies[i].mask.overlap_area(playerMask, (playerPosx-enemies[i].xPos,playerPosy-enemies[i].yPos)) > 0):
                    battle = True
                    playerDamage = 0
                    stunTimer = 0
                    battleBackground = pygame.image.load("Gamefiles/Battle-background.png")
                    enemyType = enemies[i].enemyType
                    if speed < enemies[i].speed:
                        playerTurn = False
                    else:
                        playerTurn = True
                    optionSelected = False
                    (selectedRow,selectedColumn) = (1,0)
                    enemySprite = pygame.transform.scale(enemies[i].image,(500,500))
                    battleSprite = getSpriteFrame(spritesheet, 0, 300, 100, 100, 7, False)
                    menuBackground = pygame.Rect(890,750,1000,300)
                    enemyName = render(enemyTypes[enemyType][0],50)
                    #Combat
                    while battle == True:
                        wait = False
                        screen.blit(battleBackground,(0,0))
                        screen.blit(battleSprite, (0,438))
                        screen.blit (enemySprite, (1320,60))
                        screen.blit(enemyName,(850,75))
                        clock.tick(60)
                        while playerTurn == True:
                            pygame.draw.rect(screen,(0,0,30),menuBackground, border_radius=15)
                            pygame.draw.rect(screen,(255,255,255),menuBackground,width=5, border_radius=15)
                            keys = pygame.key.get_pressed()
                            for event in pygame.event.get():
                                if event.type == pygame.QUIT or keys[pygame.K_ESCAPE]:
                                    pause = True
                                    playerTurn = False
                                    battle = False
                            clock.tick(60)
                            if (keys[pygame.K_w] or keys[pygame.K_UP]):
                                if (selectedRow > 1) and (wait == False):
                                    selectedRow = selectedRow - 1
                                    wait = True
                            elif (keys[pygame.K_a] or keys[pygame.K_LEFT]):
                                if(selectedColumn > 0) and (wait == False):
                                    selectedColumn = selectedColumn - 1
                                    wait = True
                            elif (keys[pygame.K_s] or keys[pygame.K_DOWN]):
                                if(selectedRow < len(menuOptions[selectedColumn])-1) and (wait == False):
                                    selectedRow = selectedRow + 1
                                    wait = True
                            elif (keys[pygame.K_d] or keys[pygame.K_RIGHT]):
                                if (selectedColumn < len(menuOptions)-1) and (wait == False) and (not(selectedColumn == 1 and menuOptions[2] == ["Items"])):
                                    selectedColumn = selectedColumn + 1
                                    wait = True
                            else:
                                wait = False
                            if selectedColumn >= 2:
                                selectedColumn = 2 
                            if selectedRow >= len(menuOptions[selectedColumn])-1:
                                selectedRow = len(menuOptions[selectedColumn])-1
                            menuChoices(menuOptions,selectedColumn,selectedRow)
                            #Selecting an option
                            if (keys[pygame.K_SPACE] or keys[pygame.K_RETURN]) and (optionSelected == False):
                                damage = 0
                                #Attacks
                                if selectedColumn == 0:
                                    #Types of attack
                                    if menuOptions[selectedColumn][selectedRow] == "Punch":
                                        (hit,criticalHit) = meleeHit(enemyTypes[enemyType][3],aim)
                                        damage = random.randint(1,4) + strength
                                    elif menuOptions[selectedColumn][selectedRow] == "Sword":
                                        (hit,criticalHit) = meleeHit(enemyTypes[enemyType][3],aim)
                                        damage = random.randint(1,6) + strength + level
                                    elif menuOptions[selectedColumn][selectedRow] == "Dagger":
                                        (hit,criticalHit) = meleeHit(enemyTypes[enemyType][3],aim)
                                        damage = random.randint(1,4) + aim
                                    elif menuOptions[selectedColumn][selectedRow] == "Bow":
                                        (hit,criticalHit) = rangedHit(enemyTypes[enemyType][3],aim,enemyTypes[enemyType][4],speed)
                                        damage = random.randint(5,15) + level
                                    #Rendering damage
                                    if hit == True:
                                        damageColour = 'red'
                                        if criticalHit == True:
                                            damage = damage*2
                                            damageColour = 'gold'
                                        screen.blit(damageRender(damage,damageColour),(1200,400))
                                        enemies[i].HP = enemies[i].HP - damage
                                    else:
                                        damage = 0
                                        screen.blit(damageRender("miss!",'white'),(1200,400))
                                    playerTurn = False
                                    
                                #Spells
                                elif selectedColumn == 1:
                                    (hit,criticalHit) = meleeHit(enemyTypes[enemyType][3],mana)
                                    if menuOptions[selectedColumn][selectedRow] == "Fireball" and hit == True:
                                        (currentMP,enemies[i].HP,playerTurn) = castSpell(level,currentMP,(8,20),enemies[i].HP,'orange',criticalHit)
                                    elif menuOptions[selectedColumn][selectedRow] == "Snowstorm" and hit == True:
                                        (currentMP,enemies[i].HP,playerTurn) = castSpell(level,currentMP,(10,18),enemies[i].HP,'cadetblue1',criticalHit)
                                    elif menuOptions[selectedColumn][selectedRow] == "Electrocute" and hit == True:
                                        (currentMP,enemies[i].HP,playerTurn) = castSpell(level,currentMP,(12,16),enemies[i].HP,'cyan',criticalHit)
                                    elif menuOptions[selectedColumn][selectedRow] == "Payback" and hit == True:
                                        (currentMP,enemies[i].HP,playerTurn) = castSpell(playerDamage,currentMP,(playerDamage,playerDamage),enemies[i].HP,'lightcoral',criticalHit)
                                    elif menuOptions[selectedColumn][selectedRow] == "Divine strike" and hit == True:
                                        (currentMP,enemies[i].HP,playerTurn) = castSpell(charisma,currentMP,(charisma,charisma+mana),enemies[i].HP,'goldenrod3',criticalHit)
                                    elif menuOptions[selectedColumn][selectedRow] == "Full heal":
                                        (currentMP,currentHP,playerTurn) = healingSpell(maxHP,currentHP,currentMP,level,criticalHit)
                                    if playerTurn == False and hit == False:
                                        screen.blit(damageRender("miss!",'white'),(1200,400))

                                #Items
                                elif selectedColumn == 2:
                                    #Adds up to 20 to the player's HP
                                    if menuOptions[selectedColumn][selectedRow] == "Healing potion":
                                        currentHP = currentHP + 20
                                        if currentHP > maxHP:
                                            currentHP = maxHP
                                        menuOptions[selectedColumn].pop(selectedRow)
                                    #Enemy cannot attack for 3 turns
                                    elif menuOptions[selectedColumn][selectedRow] == "Stun charge":
                                        stunTimer = 3
                                        menuOptions[selectedColumn].pop(selectedRow)
                                    #Deals 30-60 damage
                                    elif menuOptions[selectedColumn][selectedRow] == "Slime bomb":
                                        damage = random.randint(30,60)
                                        enemies[i].HP = enemies[i].HP - damage
                                        screen.blit(damageRender(damage,'yellowgreen'),(1200,400))
                                        menuOptions[selectedColumn].pop(selectedRow)
                                    playerTurn = False
                                        
                                optionSelected = True
                            else:
                                optionSelected = False
                            drawPointBars(maxHP,currentHP,maxMP,currentMP)
                            drawEnemyHP(enemies[i].HP,enemies[i].maxHP)
                            pygame.display.flip()
                        if enemies[i].HP <= 0:
                                    #Random item drops
                                    if random.randint(1,5) == 5:
                                        addToMenu(menuOptions,"Healing potion",2)
                                    if (enemyType==1) and (random.randint(1,20) == 20):
                                        addToMenu(menuOptions,"Stun charge",2)
                                    if (enemyType==2) and (random.randint(1,10) == 10):
                                        addToMenu(menuOptions,"Slime bomb",2)
                                    #Ending battle and deleting enemy
                                    battle = False
                                    enemies.pop(i)
                                    XP = XP + enemyTypes[enemyType][7] + 1
                                    if enemyType == 3:
                                        bossesDefeated = 1
                        pygame.time.wait(500)
                        if battle == True:
                            screen.blit(battleBackground,(0,0))
                            screen.blit(battleSprite, (0,438))
                            screen.blit (enemySprite, (1320,60))
                            screen.blit(enemyName,(850,75))
                            if stunTimer == 0:
                                if random.randint(0,100)/100 <enemyTypes[enemyType][8]:
                                    playerDamage = random.randint(enemyTypes[enemyType][2][0],enemyTypes[enemyType][2][1])
                                    screen.blit(damageRender(playerDamage,'red'),(350,800))
                                    currentHP = currentHP - playerDamage
                                else:
                                    screen.blit(damageRender("MISS",'white'),(350,800))
                            else:
                                screen.blit(damageRender("Stunned!",'white'),(1200,400))
                                stunTimer = stunTimer - 1
                            pygame.display.flip()
                            pygame.time.wait(500)
                        if currentHP>0:
                            playerTurn = True
                        else:
                            gameloop = False
                            battle = False
                            gameOver = True

    #Leveling up
    if XP >= level:
        levelUpText = render("LEVEL UP!",30)
        screen.blit(levelUpText,(850,50))
        pygame.display.flip()
        pygame.time.wait(1000)
        (strength,aim,speed,health,mana,charisma,gameloop) = increaseAttribute(strength,aim,speed,health,mana,charisma,gameloop)
        (level,maxHP,maxMP,currentHP,currentMP,health,mana,XP) = levelUp(level,maxHP,maxMP,currentHP,currentMP,health,mana,XP)
        
    
    #Screen borders
    if mapWidth<width:
        leftBorder = pygame.Rect(0,0,mapPosx,height)
        pygame.draw.rect(screen,(0,0,0),leftBorder)
        rightBorder = pygame.Rect((width-mapPosx),0,mapPosx,height)
        pygame.draw.rect(screen,(0,0,0),rightBorder)
    if mapHeight<height:
        upperBorder = pygame.Rect(0,0,width,mapPosy)
        pygame.draw.rect(screen,(0,0,0),upperBorder)
        lowerBorder = pygame.Rect(0,(height-mapPosy),width,mapPosy)
        pygame.draw.rect(screen,(0,0,0),lowerBorder)

    
    drawPointBars(maxHP,currentHP,maxMP,currentMP)

    

    
    screen.blit(roomName,(10,(height-30)))

    #XP and leveling up
    XPbar = pygame.Rect(510,30,900,10)
    pygame.draw.rect(screen,(40,40,40),XPbar)
    currentXPbar = XPbar = pygame.Rect(510,30,900*(XP/level),10)
    pygame.draw.rect(screen,(255,255,255),currentXPbar)
    

    mousePos = pygame.mouse.get_pos()
    colourPalette = screen.get_at(mousePos)
    att = render(str([strength,aim,speed,health,mana,charisma]),20)
    mP = render(mousePos,20)
    #screen.blit(mp,(0,200))
    pygame.display.flip()

    #Pause menu
    if pause == True:
        n = 0
        wait = False
    pauseOptions = [render("Resume",100),render("Controls",100),render("Quit",100)]
    while pause == True:
        screen.fill((0,0,20,50))
        pauseOptions[n].set_alpha(255)
        for i in range(3):
            if i != n:
                pauseOptions[i].set_alpha(100)
            screen.blit(pauseOptions[i],(100,100+(200*i)))
        pygame.display.flip()
        keys = pygame.key.get_pressed()
        for event in pygame.event.get():
            if keys[pygame.K_ESCAPE]:
                if firstEsc == False:
                    pause = False
            else:
                firstEsc = False
        clock.tick(60)
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            if n > 0 and wait == False:
                n = n - 1
                wait = True
        elif keys[pygame.K_s] or keys[pygame.K_DOWN]:
            if n < 2 and wait == False:
                n = n + 1
                wait = True
        else:
            wait = False
        if keys[pygame.K_RETURN] or keys[pygame.K_SPACE]:
            if n == 0:
                pause = False
            if n == 1:
                controlsScreen()
                pygame.time.wait(500)
            if n == 2:
                pause = False
                gameloop = False
                

    if savePoint == True:
        if charClass == "Knight":
            numClass = 1
        elif charClass == "Scavenger":
            numClass = 2
        else:
            numClass = 3
        saveFile = open(save,"w")
        saveFile.write(str(numClass))
        saveFile.close()
        saveFile = open(save,"a")
        saveData = [level,XP,strength,aim,speed,mana,health,charisma,currentRoom,playerPosx,playerPosy,keysFound,bossesDefeated]
        for x in range (len(saveData)):
            saveFile.write("\n" + str(saveData[x]))
        (currentHP,currentMP) = (maxHP,maxMP)
        saveFile.close()
        savePoint = False
            
    if mapRooms[2][1] == "Gamefiles/Upper-corridor-closed" and keysFound>0:
        mapRooms[2][1] = "Gamefiles/Upper-corridor-open"
                
        
    if gameOver == True:
        screen.fill((0,0,20,50))
        gameOverText = render("You died!",200)
        screen.blit(gameOverText,(200,440))
        pygame.display.flip()
        pygame.time.wait(1000)
        gameloop = True
        loadGame = True
        
    
pygame.quit()



