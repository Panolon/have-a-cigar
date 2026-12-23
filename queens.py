"""
This is the 8-queens problem. Place 8 queens on the chess board so no queen is threatened.
Remember this sequence: 357-142-86
"""
import random as rm
import numpy as np

# Create some objects to play with
class Square():
    def __init__(self,x_cor,y_cor,has_queen=0,is_threat=0):
        self.x_cor = x_cor
        self.y_cor = y_cor
        self.has_queen = has_queen
        self.is_threat = is_threat

    def __str__(self):
        return f"{self.x_cor, self.y_cor, self.has_queen, self.is_threat}"

class Board():
    def __init__(self,n=8):
        self.n = n
        self.board = []
        for i in range(n):
            row_brd = []
            for j in range(n):
                row_brd.append(Square(i,j,0,0))
            self.board.append(row_brd)
    
    def __str__(self):
        for i in range(self.n):
            for j in range(self.n):
                print(self.board[i][j], end='')
            print()
        return f"Board ({self.n} x {self.n})"

    def queens(self):
        for i in range(self.n):
            for j in range(self.n):
                if self.board[i][j].has_queen:
                    print("@  " ,end='')
                    continue
                if self.board[i][j].is_threat: print('*  ', end='')
                else: print("-  ",end='')
            print()
        return 0

    def thread_of(self,x,y):
        self.board[x][y].has_queen = 1
        for i in range(self.n):
            self.board[x][i].is_threat = 1
            self.board[i][y].is_threat = 1
        for k in range(1-self.n,self.n):
            if self.n > x - k >= 0 and self.n > y - k >= 0:
                self.board[x-k][y-k].is_threat = 1
            if self.n > x + k >= 0 and self.n > y - k >= 0:
                self.board[x+k][y-k].is_threat = 1

    def free_squares(self):
        sqs = []
        for i in range(self.n):
            for j in range(self.n):
                if not self.board[i][j].is_threat and not self.board[i][j].has_queen:
                    sqs.append(self.board[i][j])
        return sqs

    def is_free(self,x,y): return not self.board[x][y].has_queen and not self.board[x][y].is_threat

    def nqueens(self):
        qns = 0
        for i in range(self.n):
            for j in range(self.n):
                if self.board[i][j].has_queen:
                    qns += 1
        return qns

    def is_full(self):
        for i in range(self.n):
            for j in range(self.n):
                if self.is_free(i,j):
                    return 0
        return 1

# checks if 2 boards are identical
def are_equal(brd1, brd2):
    if brd1.n != brd2.n: return 0
    for i in range(brd1.n):
        for j in range(brd2.n):
            if (brd1.board[i][j].has_queen != brd2.board[i][j].has_queen) or (brd1.board[i][j].is_threat != brd2.board[i][j].is_threat):
                return 0
    return 1
        
# search and find

def play(grid):
    brd = Board(n=grid)
    free_sqs = brd.free_squares()
    n_free_sqs = len(free_sqs)
    i,j = rm.randint(0,grid-1), rm.randint(0,grid-1)
    trials = 0
    while n_free_sqs > 0:
        while not brd.is_free(i,j):
            i,j = rm.randint(0,grid-1), rm.randint(0,grid-1)
        #print(i,j)
        brd.thread_of(i,j)
        free_sqs = brd.free_squares()
        n_free_sqs = len(free_sqs)
                
        #brd.queens()
        # not success, begin from scratch
        if brd.nqueens() < brd.n and brd.is_full():
            brd = Board(n=grid)
            free_sqs = brd.free_squares()
            n_free_sqs = len(free_sqs)
            i,j = rm.randint(0,grid-1), rm.randint(0,grid-1)
            #print(3*brd.n*'>')
            trials += 1
    return trials + 1, brd

trs1, brd1 = play(grid=8)
trs2, brd2 = play(grid=8)

print(brd1.queens())
print(20*'>>>')
print(brd2.queens())
print(are_equal(brd1,brd2))

# How many unique combinations exist?


# model Trials ~ f(n)
def run_trials(N):
    for j in range(4,N):
        grid = j
        repeat = 10000
        trials = []
        trials_dic = {}

        for i in range(1,200*grid):
            trials_dic[i] = 0

        for time in range(repeat):
            trls = play(grid=grid)
            trials.append(trls)
            trials_dic[trls] += 1
            #print(trls*'*')

        #print(trials_dic)

        #for tr in trials_dic.keys():
        #   if trials_dic[tr] > 0:
        #        print(tr,int(repeat*trials_dic[tr]/repeat)*'*')

        # export output
        print(f'n:{j}, Average Trials: {np.mean(trials):.3f}, dev: {np.std(trials):.3f}, max: {np.max(trials)}')

