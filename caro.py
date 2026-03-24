class Caro:
    def __init__(self):
        self.board = [
            [None, None, None, None, None],
            [None, None, None, None, None],
            [None, None, None, None, None],
            [None, None, None, None, None],
            [None, None, None, None, None]
        ]
        self.winner = None
        self.turn = 'X'
        self.start = False
    
    def valid_move(self, position: tuple):
        if (position[0] >= 5 or position[0] <0) or (position[1] >= 5 or position[1] <0):
            return False
        if self.board[position[0]][position[1]] != None:
            return False   
        return True
    
    def move(self, position: tuple):
        if self.start == True:
            if self.valid_move(position):
                self.board[position[0]][position[1]] = self.turn
                if self.turn == 'X':
                    self.turn = 'O'
                else:
                    self.turn = 'X'
                
    def is_over(self):
        # Row check
        for eachRow in range(5):
            symbol = self.board[eachRow][0]
            for eachColumn in range(1,5):
                if symbol != self.board[eachRow][eachColumn] or symbol == None:
                    break
                if eachColumn == 4:
                    self.board = [
                        [None, None, None, None, None],
                        [None, None, None, None, None],
                        [None, None, None, None, None],
                        [None, None, None, None, None],
                        [None, None, None, None, None]
                    ]
                    for i in range(5):
                        self.board[eachRow][i] = symbol
                    self.winner = symbol
                    return True
                
        # Column check
        for eachColumn in range(5):
            symbol = self.board[0][eachColumn]
            for eachRow in range(1,5):
                if symbol != self.board[eachRow][eachColumn] or symbol == None:
                    break
                if eachRow == 4:
                    self.board = [
                        [None, None, None, None, None],
                        [None, None, None, None, None],
                        [None, None, None, None, None],
                        [None, None, None, None, None],
                        [None, None, None, None, None]
                    ]
                    for i in range(5):
                        self.board[i][eachColumn] = symbol
                    self.winner = symbol
                    return True
        
        # Diagonal check
        symbol = self.board[0][0]
        for i in range(1,5):
            if symbol != self.board[i][i] or symbol == None:
                break
            if i == 4:
                self.board = [
                    [None, None, None, None, None],
                    [None, None, None, None, None],
                    [None, None, None, None, None],
                    [None, None, None, None, None],
                    [None, None, None, None, None]
                ]
                for i in range(5):
                    self.board[i][i] = symbol
                self.winner = symbol 
                return True
        row = 1
        column = 3
        symbol = self.board[0][4]
        while row < 5:
            if symbol != self.board[row][column] or symbol == None:
                return False
            if row == 4:
                self.board = [
                    [None, None, None, None, None],
                    [None, None, None, None, None],
                    [None, None, None, None, None],
                    [None, None, None, None, None],
                    [None, None, None, None, None]
                ]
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
        for row in range(5):
            for column in range(5):
                if self.board[row][column] == None:            
                    return False
        return True
    
    def refresh(self):
        self.board = [
            [None, None, None, None, None],
            [None, None, None, None, None],
            [None, None, None, None, None],
            [None, None, None, None, None],
            [None, None, None, None, None]
        ]
        self.winner = None
        self.turn = 'X'
    