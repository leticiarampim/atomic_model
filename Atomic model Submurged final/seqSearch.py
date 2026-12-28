from tkinter import messagebox, Tk
from itertools import permutations
import pygame
import sys
import time

window_width = 800
window_height = 416
pygame.display.set_caption('antiga atomic model')
window = pygame.display.set_mode((window_width, window_height))

columns = 25
rows = 25
permLimit = 1
box_width = window_width // columns
box_height = window_height // rows


grid_estatic = [[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                [0,1,1,1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,1,1,1,0,0],
                [0,1,1,1,0,0,0,0,0,1,0,0,0,0,0,1,1,0,0,0,1,1,1,0,0],
                [0,1,1,1,0,0,0,0,0,1,0,0,0,0,0,1,1,0,0,0,1,1,1,0,0],
                [0,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,0,0],
                [0,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                [0,1,1,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                [0,1,1,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,1,1,0,0,0,1,1,0,0,1,1,1,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,1,1,1,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0],]
grid = []
queue = []
path = []
bg = pygame.image.load("eb.JPG")


class Box:
    def __init__(self, i, j):
        self.x = i
        self.y = j
        self.start = False
        self.wall = False
        self.target = False
        self.queued = False
        self.visited = False
        self.neighbours = []
        self.prior = None

    def draw(self, win, color):
        s = pygame.Surface((box_width -2, box_height -2), pygame.SRCALPHA)   # per-pixel alpha
        s.fill(color)
        win.blit(s, (self.x * box_width, self.y * box_height))
        #pygame.draw.rect(win, color, (self.x * box_width, self.y * box_height, box_width -2, box_height -2))

    def set_neighbours(self):
        if self.x > 0:
            self.neighbours.append(grid[self.x - 1][self.y])
        if self.x < columns - 1:
            self.neighbours.append(grid[self.x + 1][self.y])
        if self.y > 0:
            self.neighbours.append(grid[self.x][self.y - 1])
        if self.y < rows - 1:
            self.neighbours.append(grid[self.x][self.y + 1])
        if self.x > 0 and self.y > 0:
            self.neighbours.append(grid[self.x - 1][self.y - 1])
        if self.x < columns - 1 and self.y > 0:
            self.neighbours.append(grid[self.x + 1][self.y - 1])
        if self.x > 0 and self.y < rows - 1:
            self.neighbours.append(grid[self.x - 1][self.y + 1])
        if self.x < columns - 1 and self.y < rows - 1:
            self.neighbours.append(grid[self.x + 1][self.y + 1])


def permutations(start, end=[]):
    if len(start) == 0:
        perm.append(end)
    else:
        for i in range(len(start)):
            breakFunction(start[:i] + start[i+1:], end + start[i:i+1])
     

def breakFunction(start, end=[]):
    global permLimt
    if len(perm) < permLimit:
        permutations(start, end)
    else:
        pass

    
def creatGrid():
    global grid
    grid = []
    #create grid
    for i in range(columns):
        arr = []
        for j in range(rows):
            arr.append(Box(i, j))
        grid.append(arr)

    #set neighbours
    for i in range(columns):
        for j in range(rows):
            grid[i][j].set_neighbours()

creatGrid()
first = True
first2 = True
finish = False
pri = False
antTarget = []
matrixTarget = []
perm =[]
pathAux = []
firstAux = []
endbox = []
startCount = 0
def initialState():
    global path
    global first
    global first2
    global matrixTarget
    global antTarget
    global finish
    global pri
    global perm
    global firstAux
    global queue
    global pathAux
    global endbox
    global startCount
    findPath = False
    begin_search = False
    target_box_set = False
    start_box_set = False
    searching = True
    target_box = None
    target_count = 0
    startXY = []
    window.fill([255,255,255])
    window.blit(bg, (0, 0))
    for i in range(columns):
            for j in range(rows):
                box = grid[i][j]
                box.draw(window,(20,20,20,50))
                if box.wall or (grid_estatic[j][i] == 1):
                    grid[i][j].wall = True
                    box.draw(window,(90,90,90,200))
    while True:
        if(first):
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                #mouse controlls
                elif event.type == pygame.MOUSEMOTION:
                    x = pygame.mouse.get_pos()[0]
                    y = pygame.mouse.get_pos()[1]
                    # Draw wall
                    if event.buttons[0] and (startCount < 2):
                        i = x// box_width
                        j = y// box_height
                        if(startCount == 0 ):
                            firstAux = [i,j]
                            print(i,j)
                            grid[i][j].start = True
                            grid[i][j].visited = True
                            start_box_set = True
                            start_box = grid[i][j]
                            start_box.start = True
                            start_box.visited = True
                            queue.append(grid[i][j])
                            startCount =startCount + 1
                        elif(startCount == 1 and (int(firstAux[0]) != int(i) and int(firstAux[1]) != int(j)) ):
                            endbox = [i,j]
                            grid[i][j].start = True
                            startCount =startCount + 1
                            
                        
                    #set target
                    if event.buttons[2]:
                        i = x// box_width
                        j =y// box_height
                        aux = [i,j]
                        if(target_count == 0):
                            target_box = grid[i][j]
                            target_box.target = True
                            target_box_set = True
                            antTarget = aux
                            matrixTarget.append(aux)
                            target_count = 1
                        else:
                            if(target_count == 1):
                                grid[i][j].target = True
                                if int(antTarget[0]) == int(aux[0]) and int(antTarget[1]) == int(aux[1]):
                                       pass
                                else:
                                    matrixTarget.append(aux)
                                    target_count = 2
                            else:
                                add = True
                                for k in matrixTarget:
                                    print(k, aux)
                                    if int(k[0]) == int(aux[0]) and int(k[1]) == int(aux[1]):
                                        add = False
                                if(add):
                                    grid[i][j].target = True
                                    matrixTarget.append(aux)
                # start algorithm
                if event.type == pygame.KEYDOWN and target_box_set:  
                    breakFunction(matrixTarget)            
                    matrixTarget = list(perm.pop(0))
                    matrixTarget.append(endbox)
                    begin_search = True

            
        else:
            pygame.event.pump()
            if(not begin_search and not finish):
                print(antTarget)
                grid[antTarget[0]][antTarget[1]].start = True
                grid[antTarget[0]][antTarget[1]].visited = True
                start_box_set = True
                start_box = grid[antTarget[0]][antTarget[1]]
                start_box.start = True
                start_box.visited = True
                queue.append(grid[antTarget[0]][antTarget[1]])
                print(matrixTarget)
                try:
                    popped = matrixTarget.pop(0)
                    if int(antTarget[0]) == int(popped[0]) and int(antTarget[1]) == int(popped[1]):
                        popped = matrixTarget.pop(0)
                    antTarget = popped
                    target_box = grid[antTarget[0]][antTarget[1]]
                    target_box.target = True
                    target_box_set = True
                    time.sleep(1)
                    begin_search = True
                except Exception as e:
                    print(e)
                    pri = True
                    if(len(pathAux) < len(path) or first2):
                        print(len(pathAux), len(path))
                        path = pathAux
                    pathAux = []
                    first2 = False
                    print("finisih")
                    try:
                        antTarget = firstAux
                        grid[antTarget[0]][antTarget[1]].start = True
                        grid[antTarget[0]][antTarget[1]].visited = True
                        start_box_set = True
                        start_box = grid[antTarget[0]][antTarget[1]]
                        start_box.start = True
                        start_box.visited = True
                        queue = []
                        queue.append(grid[antTarget[0]][antTarget[1]])
                        perm = list(perm)
                        for i in perm:
                            print("perm",i)
                        matrixTarget = list(perm.pop(0))   
                        matrixTarget.append(endbox)
                        print("mt",matrixTarget)
                        popped = matrixTarget.pop(0)
                        if int(antTarget[0]) == int(popped[0]) and int(antTarget[1]) == int(popped[1]):
                            popped = matrixTarget.pop(0)
                        antTarget = popped
                        target_box = grid[antTarget[0]][antTarget[1]]
                        target_box.target = True
                        target_box_set = True
                        time.sleep(1)
                        begin_search = True
                    except:
                        finish = True
                        pri = True
                        print("finisih2")
                        break


        if(finish):
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            for i in range(columns):
                for j in range(rows):
                    box = grid[i][j]
                    if box.wall or (grid_estatic[j][i] == 1):
                        grid[i][j].wall = True
                        box.draw(window,(90,90,90,200))
            for i in path:
                i.draw(window,(0,0,200,200))

            pygame.display.flip()
            if(pri):
                t = time.localtime()
                current_time = time.strftime(".\IMGseq\%H-%M-%S-MRAPIDO", t)
                current_time = current_time + ".jpg"
                pygame.image.save(window, current_time)
                pri = False
        else:
            if begin_search:
                    if len(queue) > 0 and searching:
                        current_box = queue.pop(0)
                        current_box.visited = True
                        if current_box == target_box:
                            searching = False
                            while current_box.prior != start_box:
                                pathAux.append(current_box.prior)
                                current_box = current_box.prior
                            findPath = True
                        else:
                            for neighbour in current_box.neighbours:
                                if not neighbour.queued and not neighbour.wall:
                                    neighbour.queued = True
                                    neighbour.prior = current_box
                                    queue.append(neighbour)
                    else:
                        if searching:
                            Tk().wm_withdraw()
                            messagebox.showinfo("No Solution", "There is no solutios!")
                            searching = False   

            for i in range(columns):
                for j in range(rows):
                    box = grid[i][j]
                    if box.queued:
                        box.draw(window,(200,0,0,100))
                    if box.visited:
                        box.draw(window,(0,200,0,100))

                    if box.start:
                        box.draw(window,(0,200,200,255))
                    if box.target:
                        box.draw(window,(200,200,0,255))
                        
            if(findPath):
                for i in pathAux:
                    i.draw(window,(0,0,200,200))

            pygame.display.flip()
            if(findPath):
                time.sleep(1.5)
                first = False
                print("finish")
                break


def main():
    while(True):
        initialState()
        creatGrid()

main()
