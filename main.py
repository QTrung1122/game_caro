import pygame
from ui import *
from caro import *
from mode import *
import random


def main():
    SCREEN_WIDTH = 800
    SCREEN_HEIGHT = 500
    NOT_SET = 0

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
    menu = Menu(SCREEN_WIDTH, SCREEN_HEIGHT, BUTTON_WIDTH, BUTTON_HEIGHT, BUTTON_GAP, (0,0,0))
    gameboard = None 
    score_board = ScoreBoard(SCREEN_WIDTH, SCREEN_HEIGHT, 'X', 'O')

    # Initiate game object
    caro = None
    getBoardSize = GetBoardSize(SCREEN_WIDTH, SCREEN_HEIGHT, BUTTON_WIDTH, BUTTON_HEIGHT, BUTTON_GAP)
    getFirstPlayer = GetFirstPlayer(SCREEN_WIDTH, SCREEN_HEIGHT, BUTTON_WIDTH, BUTTON_HEIGHT, BUTTON_GAP)
    boardSize = NOT_SET
    human_go_first = None
    ai_turn = False

    while running: 
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                running = False 
        if mode == Mode.NONE:
            menu.draw(screen, SCREEN_WIDTH, SCREEN_HEIGHT, BUTTON_HEIGHT, BUTTON_GAP)
            mode = menu.choice_check(events)
            if mode != Mode.NONE:
                screen.fill((0,0,0))               
        elif mode == Mode.PVP:
            if boardSize is NOT_SET:
                getBoardSize.draw(screen, SCREEN_WIDTH)
                boardSize = getBoardSize.get_board_size()
                if boardSize:
                    gameboard = GameBoard(SCREEN_HEIGHT, SCREEN_HEIGHT, 3, boardSize)
                    caro = Caro(boardSize)
                    caro.start = True
            else:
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
                        caro.start = False
                        boardSize = 0
                        mode = Mode.NONE
        elif mode == Mode.PVAI:
            if boardSize is NOT_SET:
                getBoardSize.draw(screen, SCREEN_WIDTH)
                boardSize = getBoardSize.get_board_size()
                if boardSize:
                    gameboard = GameBoard(SCREEN_HEIGHT, SCREEN_HEIGHT, 3, boardSize)
                    caro = Caro(boardSize)
                    caro.start = True
            
            elif human_go_first is None:
                getFirstPlayer.draw(screen, SCREEN_WIDTH)
                human_go_first = getFirstPlayer.get_first_player(events)
            else:
                gameboard.draw(screen, caro.board)
                score_board.draw(screen)
            
                if not human_go_first and caro.move_count() == 0:
                    ai_move = random.choice(caro.get_possible_moves())                
                    caro.move(ai_move)
                if not ai_turn:
                    input = gameboard.get_input(events)
                    if input:
                        caro.move(input)
                        ai_turn = True
                else:
                    ai_move_score, ai_move = minimax(caro, 4, True, caro.turn)
                    print("AI thinking...")
                    print(f"AI evaluated move: {ai_move} with score {ai_move_score}")
                    if ai_move:
                        print(f"AI move: {ai_move} with score {ai_move_score}")
                        caro.move(ai_move)
                        ai_turn = False
                if caro.is_over() == True or caro.full():
                    if caro.winner:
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
                        boardSize = 0
                        human_go_first = None
                        mode = Mode.NONE
        elif mode == Mode.EXIT:
            running = False
        pygame.display.flip()
        
    pygame.quit()

def player(board):
# this function return the symbol of the current player
    x_count = 0
    o_count = 0
    for row in board:
        for cell in row:
            if cell == 'X':
                x_count += 1
            elif cell == 'O':
                o_count += 1
    if x_count > o_count:
        return 'O'
    return 'X'

def get_moves(board):
    moves = []
    for row in range(board.size):
        for column in range(board.size):
            if board.board[row][column] is None:
                moves.append((row, column))
    return moves

def winner(board):
    # Row check
    for eachRow in range(board.size):
        symbol = board.board[eachRow][0]
        for eachColumn in range(1,board.size):
            if symbol != board.board[eachRow][eachColumn] or symbol == None:
                break
            if eachColumn == board.size - 1:
                return symbol
    # Column check
    for eachColumn in range(board.size):
        symbol = board.board[0][eachColumn]
        for eachRow in range(1,board.size):
            if symbol != board.board[eachRow][eachColumn] or symbol == None:
                break
            if eachRow == board.size - 1:
                return symbol
    # Diagonal check (top-left to bottom-right)
    symbol = board.board[0][0]
    for i in range(1,board.size):
        if symbol != board.board[i][i] or symbol == None:
            break
        if i == board.size - 1:
            return symbol
    # Diagonal check (top-right to bottom-left)
    symbol = board.board[0][board.size - 1]
    for i in range(1,board.size):
        if symbol != board.board[i][board.size - 1 - i] or symbol == None:
            break
        if i == board.size - 1:
            return symbol
    return None

def evaluate(board, symbol):
    if winner(board) == symbol:
        return 1
    elif winner(board) is not None:
        return -1
    else:
        return 0

def minimax(board, symbol):
# this function return the optimal move for the current turn
    max = -2
    best_move = None
    moves = get_moves(board)
    # for move in moves:
    #     board.move(move)
    #     score = -minimax(board, symbol)
    #     board.undo_move(move)
    #     if score > max:
    #         max = score
    #         best_move = move
    pass
main()