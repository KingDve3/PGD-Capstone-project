from random import randint
import pgzrun

HEIGHT= 400
WEIGHT= 400

TITLE = "Rat Escape"

score= 0 
time_left = 20
is_game_over = False

timer_box = Rect(0, 0, 150, 150)

timer_box.move_ip(700, 100)

def draw():
    screen.draw.filled_rect(timer_box, "red")

    screen.draw.textbox(str(time_left), timer_box, color="blue")

rat = Actor("rat")
rat.pos = 100,150

def move_rat():
    rat.x=randint(50,350)
    rat.y=randint(50,350)

def on_mouse_down(pos):
    if rat.collidepoint(pos):
        message="Got It!"
        score = score + 1
        move_rat()
        time_left = 20
    else:
        game_over()

def game_over():
    global time_left,is_game_over
    message = f"Game over!\nYou have a score of {score}"
    time_left = 0
    is_game_over = True

        