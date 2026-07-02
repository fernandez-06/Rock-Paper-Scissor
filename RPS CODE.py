import turtle
import random

# screen
scr = turtle.Screen()
scr.title('Rock, Paper, Scissor')
scr.setup(700,600)
scr.bgcolor('gray10')
scr.tracer(0)

# pen
pen = turtle.Turtle()
pen.hideturtle()
pen.penup()
pen.color('MistyRose')
pen.speed(0)

# displaying score
score_pen = turtle.Turtle()
score_pen.hideturtle()
score_pen.penup()
score_pen.color('tan1')
score_pen.speed(0)

# global scores
player = 0
computer = 0
choice = ['Rock','Paper','Scissor']

def score_display():
    score_pen.clear()
    score_pen.goto(0,-260)
    score_pen.write(f'Player : {player} || Computer : {computer} ',
                    align='center', font=('Times New Roman',18,'normal'))

pen.goto(0,260)
pen.write('ROCK, PAPER, SCISSOR',align='center',font=('Times New Roman',24,'bold'))

def instruction():
    pen.goto(-280,180)
    pen.write('* Press R for \'Rock\' | Press P for \'Paper\' | Press S for \'Scissor\' \n'
              '* Rock beats Scissor, Paper beats Rock, Scissor beats Paper',
              font=('Times New Roman',18,'normal'))

def game_choice(player_choice, computer_choice):
    pen.clear()
    pen.goto(0,260)
    pen.write('ROCK, PAPER, SCISSOR',align='center',font=('Times New Roman',24,'bold'))
    instruction()

    pen.goto(0,80)
    pen.write(f'Your Choice : {player_choice}',align='center',font=('Times New Roman',20,'normal'))
    pen.goto(0,40)
    pen.write('Vs',align='center',font=('Times New Roman',20,'italic'))
    pen.goto(0,0)
    pen.write(f'Computer Choice : {computer_choice}',align='center',font=('Times New Roman',20,'normal'))
    result(player_choice, computer_choice)

def result(player_choice, computer_choice):
    global player, computer   # make sure we update global scores

    if player_choice == computer_choice:
        pen.goto(0,-80)
        pen.write('Ohkoh... It\'s a TIE!...',align='center',font=('Times New Roman',20,'normal'))
    elif player_choice == 'Paper' and computer_choice == 'Rock':
        pen.goto(0,-80)
        pen.write('HooHoo... You WON!...\nPaper beats Rock',align='center',font=('Times New Roman',20,'normal'))
        player += 5
    elif player_choice == 'Rock' and computer_choice == 'Paper':
        pen.goto(0,-80)
        pen.write('HoNoo... Computer WON!...\nPaper beats Rock',align='center',font=('Times New Roman',20,'normal'))
        computer += 5
    elif player_choice == 'Rock' and computer_choice == 'Scissor':
        pen.goto(0,-80)
        pen.write('HooHoo... You WON!...\nRock beats Scissor',align='center',font=('Times New Roman',20,'normal'))
        player += 5
    elif player_choice == 'Scissor' and computer_choice == 'Rock':
        pen.goto(0,-80)
        pen.write('HoNoo... Computer WON!...\nRock beats Scissor',align='center',font=('Times New Roman',20,'normal'))
        computer += 5
    elif player_choice == 'Paper' and computer_choice == 'Scissor':
        pen.goto(0,-80)
        pen.write('HoNoo... Computer WON!...\nScissor beats Paper',align='center',font=('Times New Roman',20,'normal'))
        computer += 5
    elif player_choice == 'Scissor' and computer_choice == 'Paper':
        pen.goto(0,-80)
        pen.write('HooHoo... You WON!...\nScissor beats Paper',align='center',font=('Times New Roman',20,'normal'))
        player += 5

    score_display()

def Rock():
    computer_choice = random.choice(choice)
    game_choice('Rock', computer_choice)

def Paper():
    computer_choice = random.choice(choice)
    game_choice('Paper', computer_choice)

def Scissor():
    computer_choice = random.choice(choice)
    game_choice('Scissor', computer_choice)

scr.listen()
scr.onkeypress(Rock,'R')
scr.onkeypress(Paper,'P')
scr.onkeypress(Scissor,'S')

instruction()
score_display()

scr.mainloop()
