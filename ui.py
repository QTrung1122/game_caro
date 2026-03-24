import pygame
from mode import *

class Button:
    def __init__(self ,title, x, y, width, height):
        self.black = (0,0,0)
        self.gray = (100, 100, 100)
        self.white = (255, 255, 255) 
        self.button_color  = self.black
        self.button = pygame.Rect(x,y, width, height)
        self.title = title
    
    def draw(self, screen):
        mouse_pos = pygame.mouse.get_pos()
        if self.button.collidepoint(mouse_pos):
            button_color = self.white
            text = pygame.font.Font("C:/Windows/Fonts/arial.ttf", 25).render(self.title, True, self.black)
            
        else:
            button_color = self.button_color
            text = pygame.font.Font("C:/Windows/Fonts/arial.ttf", 25).render(self.title, True, self.white)
        text_postion = text.get_rect(center = self.button.center) 
        pygame.draw.rect(screen, button_color, self.button, border_radius=10) 
        screen.blit(text, text_postion)
    
class Text:
    def __init__(self, text, color, size):
        self.text = pygame.font.Font("C:/Windows/Fonts/arial.ttf", size).render(text, True, color)
        
    def get_width(self):
        return self.text.get_width()
    
    def get_height(self):
        return self.text.get_height()
        
    def draw(self, screen, text_position):
        screen.blit(self.text, text_position)
        
    def draw_middle(self, screen, screen_width, y):
        text_position = int(screen_width/2 - self.get_width()/2)
        screen.blit(self.text, text_position)
        
class Menu:
    def __init__(self, SCREEN_WIDTH, SCREEN_HEIGHT, BUTTON_WIDTH, BUTTON_HEIGHT, BUTTON_GAP, BUTTON_COLOR, TITLE_COLOR):
        self.game_title = Text("Caro", TITLE_COLOR, 100)
        self.buttons = [
            Button("Người vs Người" ,SCREEN_WIDTH/2 - BUTTON_WIDTH/2, SCREEN_HEIGHT-BUTTON_HEIGHT*3 - BUTTON_GAP*3, BUTTON_WIDTH, BUTTON_HEIGHT),
            Button("Người vs Máy" ,SCREEN_WIDTH/2 - BUTTON_WIDTH/2, SCREEN_HEIGHT-BUTTON_HEIGHT*2 - BUTTON_GAP*2, BUTTON_WIDTH, BUTTON_HEIGHT),
            Button("Thoát" ,SCREEN_WIDTH/2 - BUTTON_WIDTH/2, SCREEN_HEIGHT-BUTTON_HEIGHT*1 - BUTTON_GAP*1, BUTTON_WIDTH, BUTTON_HEIGHT)
        ]         

    def draw(self, screen, screen_width, screen_height, button_height, button_gap):
        screen.fill((255, 192, 203))
        self.game_title.draw(screen, (screen_width / 2 - self.game_title.get_width()/2, (screen_height-button_height*3 - button_gap*3)/2 - self.game_title.get_height()/2))
        for button in self.buttons:
            button.draw(screen)
    
    def choice_check(self):
        for event in pygame.event.get():
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = event.pos
                modes = len(self.buttons)
                for mode in range(modes):
                    if self.buttons[mode].button.collidepoint(mouse_pos):
                        return Mode(mode)
        return Mode.NONE
    
class GameBoard:
    def __init__(self, screen_width, screen_height, cross_line_size):
        self.width = screen_height
        self.height = screen_height
        self.lineSize = cross_line_size
        self.cellSize = (screen_width - cross_line_size * 6)/ 5 
        self.font = pygame.font.Font(None, int(self.cellSize-10))
    
    def get_input(self, events):
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN:
                x, y = event.pos
                column = int(x / self.cellSize)
                row = int(y / self.cellSize)
                return (row, column)
    
    def draw(self, screen, board):
        pygame.draw.rect(screen, (0,0,0), (0,0, self.height, self.height))
        # draw symbol
        for row in range(5):
            for column in range(5):
                if board[row][column] != None:
                    symbol = board[row][column]
                    symbol_text = None
                    if symbol == 'X':
                        symbol_text = self.font.render(symbol, True,(255, 0, 0))
                    elif symbol == 'O':
                        symbol_text = self.font.render(symbol, True,(0, 0, 255))
                    if symbol_text != None:
                        screen.blit(symbol_text, (column*self.cellSize+self.cellSize/4+self.lineSize+5, row*self.cellSize+self.cellSize/4+self.lineSize+5))
        
        # draw line
        for i in range(0,6):
            pygame.draw.line(screen, (255,255,255), (i*(self.cellSize+self.lineSize),0), (i*(self.cellSize+self.lineSize), self.height), self.lineSize)
            pygame.draw.line(screen, (255,255,255), (0,(self.cellSize+self.lineSize)*i), (self.width, (self.lineSize+self.cellSize)*i), self.lineSize)
        
    
class ScoreBoard:
    def __init__(self, screen_width, screen_height, player1, player2):
        self.__score = {
            player1: 0,
            player2: 0
        }
        self.player1 = player1
        self.player2 = player2
        self.winning_announce = None        
        self.dash_board_width = screen_width - screen_height
        self.dash_board_height = screen_height
        self.player_score_font = pygame.font.Font(None, 30)
        self.dash_board_score_title = Text("Score", (0, 0, 0), 50)
        
        self.title_x = int(self.dash_board_height + (self.dash_board_width - self.dash_board_score_title.get_width())/2)
        self.button_width = int(2/3 * self.dash_board_width)
        self.button_height = 30
        self.button_x = int(self.dash_board_height + (self.dash_board_width-self.button_width)/2)
        self.button_y_off_set = 30
        self.restart = 0
        self.reset = 1
        self.menu = 2
        self.buttons = [
            Button("Chơi lại", self.button_x, self.dash_board_height-(self.button_y_off_set*3 + self.button_height *3), self.button_width, self.button_height),
            Button("Reset điểm", self.button_x, self.dash_board_height-(self.button_y_off_set*2 + self.button_height *2), self.button_width, self.button_height),
            Button("Đổi chế độ", self.button_x, self.dash_board_height-(self.button_y_off_set*1 + self.button_height *1), self.button_width, self.button_height)
        ]    
        self.first_block_height = self.dash_board_score_title.get_height() + 30
        
    def score_update(self, player):
        self.__score[player] += 1
    
    def scrore_reset(self):
        for player_score in self.__score:
            self.__score[player_score] = 0
            
    def set_winning_announce(self, winning_announce):
        self.winning_announce = winning_announce
    
    def choice_check(self, events):
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = event.pos
                choices = len(self.buttons)
                for choice in range(choices):
                    if self.buttons[choice].button.collidepoint(mouse_pos):
                        return choice
            
    def draw(self, screen):
        pygame.draw.rect(screen, (255, 192, 203), (self.dash_board_height, 0, self.dash_board_width, self.dash_board_height))
        self.dash_board_score_title.draw(screen, (self.title_x, 30))
        player1_text = self.player_score_font.render(f"{self.player1}: {self.__score[self.player1]}", True, (0, 0, 0))
        player2_text = self.player_score_font.render(f"{self.player2}: {self.__score[self.player2]}", True, (0, 0, 0))

        screen.blit(player1_text, (self.dash_board_height+30, self.first_block_height +30))
        screen.blit(player2_text, (self.dash_board_height+30 +150, self.first_block_height +30))
        if self.winning_announce:
            font = pygame.font.Font("C:/Windows/Fonts/arial.ttf", 70)
            winning_announce =font.render(self.winning_announce, True, (255,0,0))
            x = self.dash_board_height+(self.dash_board_width-winning_announce.get_width())/2
            y = self.first_block_height + player1_text.get_height() + 100
            screen.blit(winning_announce, (x, y))
        for button in self.buttons:
            button.draw(screen)
        