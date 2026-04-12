class Caro:
    def __init__(self, size):
        self.board = []
        if size == 5:
            self.board = [
                [None, None, None, None, None],
                [None, None, None, None, None],
                [None, None, None, None, None],
                [None, None, None, None, None],
                [None, None, None, None, None]
            ]
        elif size == 3:
            self.board = [
                [None, None, None],
                [None, None, None],
                [None, None, None]
            ]

        self.winner = None
        self.turn = 'X'
        self.start = False
        self.size = size
        self.move_stack = []  # Stack to track moves
    
    def valid_move(self, position: tuple):
        if (position[0] >= self.size or position[0] <0) or (position[1] >= self.size or position[1] <0):
            return False
        if self.board[position[0]][position[1]] != None:
            return False   
        return True
    
    def get_possible_moves(self):
        moves = []
        for row in range(self.size):
            for column in range(self.size):
                if self.board[row][column] is None:
                    moves.append((row, column))
        return moves
    
    def move_count(self):
        return len(self.move_stack)
    
    def move(self, position: tuple):
        if self.start == True:
            if self.valid_move(position):
                self.board[position[0]][position[1]] = self.turn
                self.move_stack.append(position)  # Push move onto stack
                if self.turn == 'X':
                    self.turn = 'O'
                else:
                    self.turn = 'X'
                
    def is_over(self):
        # Row check
        for eachRow in range(self.size):
            symbol = self.board[eachRow][0]
            for eachColumn in range(1,self.size):
                if symbol != self.board[eachRow][eachColumn] or symbol == None:
                    break
                if eachColumn == self.size - 1:
                    self.reset_board()
                    for i in range(self.size):
                        self.board[eachRow][i] = symbol
                    self.winner = symbol
                    return True
                
        # Column check
        for eachColumn in range(self.size):
            symbol = self.board[0][eachColumn]
            for eachRow in range(1,self.size):
                if symbol != self.board[eachRow][eachColumn] or symbol == None:
                    break
                if eachRow == self.size - 1:
                    self.reset_board()
                    for i in range(self.size):
                        self.board[i][eachColumn] = symbol
                    self.winner = symbol
                    return True
        
        # Diagonal check
        symbol = self.board[0][0]
        for i in range(1,self.size):
            if symbol != self.board[i][i] or symbol == None:
                break
            if i == self.size - 1:
                self.reset_board()
                for i in range(self.size):
                    self.board[i][i] = symbol
                self.winner = symbol 
                return True
        row = 1
        column = self.size - 2
        symbol = self.board[0][self.size - 1]
        while row < self.size:
            if symbol != self.board[row][column] or symbol == None:
                return False
            if row == self.size - 1:
                self.reset_board()
                while row >= 0:
                    self.board[row][column] = symbol
                    row -= 1
                    column +=1
                self.winner = symbol
                return True
            row += 1
            column -= 1
        return False
    
    def full(self):
        for row in range(self.size):
            for column in range(self.size):
                if self.board[row][column] == None:            
                    return False
        return True
    
    def reset_board(self):
        for row in range(self.size):
            for column in range(self.size):
                self.board[row][column] = None
        self.move_stack = []  # Clear move stack
    
    def refresh(self):
        self.reset_board()
        self.winner = None
        self.turn = 'X'
        self.move_stack = []  # Clear move stack on refresh
    
    def undo_move(self, position: tuple):
        # Clear the position
        self.board[position[0]][position[1]] = None
        # Remove move from stack
        if self.move_stack and self.move_stack[-1] == position:
            self.move_stack.pop()
        # Switch turn back to previous player
        if self.turn == 'X':
            self.turn = 'O'
        else:
            self.turn = 'X'
    
     