"""A module for solving arbitrary Sudoku boards."""

class board():
    def init(self, boardState=None):
        if boardState == None:
            boardState = [[None]*9]*9
        self.board = boardState
        if not self.analyzeLegality():
            raise ValueError("Not a valid Sudoku board.")
        self.notes = {}
        for row in range(9):
            for col in range(9):
                if self.board[row][col] == None:
                    self.notes[(row,col)] = set(*range(1:10))
                else:
                    self.notes[(row,col)] = set([self.board[row][col]])

    def analyzeLegality(self):
        """Returns a boolean representing whether the current boardstate
        is legal.
        """
        for index in range(9):
            row = self.getRow(index)
            column = self.getColumn(index)
            box = self.getBox(index)
            for num in range(1,10):
                if num in row:
                    if not row.index(num) == row.index(num, -1):
                        return False
                if num in column:
                    if not column.index(num) == column.index(num, -1):
                        return False
                if num in box:
                    if not box.index(num) == column.index(num, -1):
                        return False
        return True


    def getRow(self, index):
        return self.board[index]

    def getColumn(self, index):
        return [row[index] for row in self.board]

    def getBox(self, index):
        boxRow = index // 3
        boxRow *= 3
        boxCol = index % 3
        boxCol *= 3
        return [row[boxCol:boxCol+2] for row in self.board[boxRow:boxRow+2]]

    def getBoxNumber(self, row, column):
        """Get the box number of the given cell."""
        return row // 3 + (3 * (column // 3))

    def cellEliminate(self, rowIndex, columnIndex):
        """Checks each possible number for a cell in notes and removes
        any which are already on the board in a matching box, row, or
        column. Returns what numbers remain possible afterwards.
        """
        possibilities = self.notes[(rowIndex,columnIndex)]
        if len(possibilities) < 2:
            return possibilities
        row = self.getRow(rowIndex)
        column = self.getColumn(columnIndex)
        box = self.getBox(self.getBoxNumber(rowIndex,columnIndex))
        taken = set(row) | set(column) | set(box)
        possibilities -= taken
        self.notes[(rowIndex, columnIndex)] = possibilities
        return possibilities

    def naiveCheck(self):
        """Repeatedly fills in cells by checking if there is only one
        possibility for the cell. Ends after the entire board has been
        analyzed with no new cells filled in.
        """
        finished = False
        while not finished:
            finished = True
            for row in range(9):
                for column in range(9):
                    if self.board[row][column] == None:
                        cell = self.cellEliminate(row,column)
                        if len(cell) == 1:
                            self.board[row][column] = cell[0]
                            finished = False

    def smartCheck(self):
        """Check a cell to see if there exists only one possibility
        for an element to place within it. If there is one possibility
        alone, mark it on the board and then recursively check the
        cells within the same row, column, and box as the newly marked
        cell.
        """
        pass

    def additiveSets(self, collection):
        """Take a collection of nine cells which share numerals and
        analyze them by detecting if any set of length N exists such
        that N cells exist which are the only cells which the numerals
        comprising the set may be placed within.
        """
        pass

    def subtractiveSets(self, collection):
        """Take a collection of nine cells which share numerals and
        analyze them by detecting if any set of length N exists such
        that N cells exist which may only contain numerals within the
        set.
        """
        pass

    def eliminateAmbiguities(self):
        """Analyze board state for configurations which are impossible
        due to rendering the board illegal by way of having multiple
        solutions, and remove them from self.notes.
        """
        pass
                
    

    
