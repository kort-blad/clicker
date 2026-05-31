import pgzrun
import random
WIDTH = 600
HEIGHT = 400

TITLE = "Clicker Heroes"
FPS = 30
enemy=Actor("enemy",(400,220))
fon=Actor("fon")
bonus_1 = Actor("bonus", (100, 100))
bonus_2 = Actor("bonus", (100, 200))
base=50
hp=50
damage=2
count=10000
price1 = 15
price2 = 200 
bad=[
    'enemy',
    'enemy_2',
    'enemy_3',
    'enemy_4',
    'enemy_5'
]
select=0

    

def draw():
    global count, damage, hp,price1,price2,select,base
    fon.draw()
    enemy.draw()
    screen.draw.text(str(hp), center=(400, 130), color="#DC143C", fontsize = 30, background="#FFE4B5")
    screen.draw.text(str(count), center=(570, 30), color="black", fontsize = 30)
    bonus_1.draw()
    screen.draw.text("1 урон каждые 2с", center=(100, 80), color="black", fontsize = 20)
    screen.draw.text(str(price1), center=(100, 110), color="black", fontsize = 20)
    bonus_2.draw()
    screen.draw.text("5 очков каждые 2с", center=(100, 180), color="black", fontsize = 20)
    screen.draw.text(str(price2), center=(100, 210), color="black", fontsize = 20)
    if hp == 0:
        screen.draw.text(('Вы победили монстра'),(100,200),color="black", fontsize = 30)
    if hp <= 0:
            count += 1
            enemy.image=random.choice(bad)
            #enemy.image=bad[select]
            hp = base + 5
            base = hp

def update():
    global count, damage, hp,price1,price2,select,base
    if hp <= 0:
        count += 1
        enemy.image=random.choice(bad)
        #enemy.image=bad[select]
        hp = base + 5
        base = hp

def on_mouse_down(button, pos):
    global count, damage, hp,price1,price2,select,base
    if button==mouse.LEFT and enemy.collidepoint(pos):
        hp-=damage
        enemy.y = 200
        animate(enemy, tween='bounce_end', duration=0.5, y=230)
    elif button==mouse.LEFT and bonus_1.collidepoint(pos) and count >= price1:
        
            clock.schedule_interval(for_bonus_1, 2)
            count -= price1
    elif button==mouse.LEFT and bonus_2.collidepoint(pos) and count >= price2:
        clock.schedule_interval(for_bonus_2, 2)
        count -= price2


def for_bonus_1():
    global hp
    if hp >= 0:
        hp -= 1


def for_bonus_2():
    global count
    count += 5

pgzrun.go()