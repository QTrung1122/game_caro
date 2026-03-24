import pygame
from ui import *
from caro import *
from mode import *

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 500

BUTTON_WIDTH = 300
BUTTON_HEIGHT = 70
BUTTON_GAP = 30
BUTTON_COLOR = (150, 150, 150)
TEXT_COLOR = (255, 255, 255)

pygame.init() 

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

running = True

mode = Mode.NONE

# Initiate UI object
menu = Menu(SCREEN_WIDTH, SCREEN_HEIGHT, BUTTON_WIDTH, BUTTON_HEIGHT, BUTTON_GAP,BUTTON_COLOR, TEXT_COLOR)
gameboard = GameBoard(SCREEN_HEIGHT, SCREEN_HEIGHT, 3) # cross line 3px
score_board = ScoreBoard(SCREEN_WIDTH, SCREEN_HEIGHT, 'X', 'O')

# Initiate game object
caro = Caro()

while running: 
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            running = False 
    if mode == Mode.NONE:
        menu.draw(screen, SCREEN_WIDTH, SCREEN_HEIGHT, BUTTON_HEIGHT, BUTTON_GAP)
        mode = menu.choice_check()
        if mode != Mode.NONE:
            screen.fill((0,0,0))
            caro.start = True
    elif mode == Mode.PVP:
        gameboard.draw(screen, caro.board)
        score_board.draw(screen)
        input = gameboard.get_input(events)
        if input:
            caro.move(input)
        if caro.is_over() == True or caro.full():
            if caro.winner and caro.start == True:
                score_board.score_update(caro.winner)
                score_board.set_winning_announce(f"{caro.winner} thắng!")
            elif caro.winner == None:
                score_board.set_winning_announce("Hòa")
            caro.start = False
        choice = score_board.choice_check(events) 
        
        if choice != None:
            if choice == score_board.restart:
                score_board.set_winning_announce(None)
                caro.refresh()
                caro.start = True
            elif choice == score_board.reset:
                score_board.scrore_reset()
            else:
                mode = Mode.NONE
    elif mode == Mode.PVAI:
        pass
    elif mode == Mode.EXIT:
        running = False
    pygame.display.flip()
    
pygame.quit()

