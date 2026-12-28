from tkinter import messagebox, Tk
import pygame
import sys
import time
import random

# Definições de cores
COR_FIXA = (255, 0, 0)  # vermelho para o caminho

random.seed(5)
window_width = 1164
window_height = 688
pygame.display.set_caption('Atomic model Submurged final')
window = pygame.display.set_mode((window_width, window_height))

columns = 25
rows = 25

box_width = window_width // columns
box_height = window_height // rows

grid_estatic = [[0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0],
                [1,1,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,1,1,0,0,0,0,1,1],
                [1,1,1,0,0,0,1,0,0,0,0,0,0,1,0,0,0,1,1,0,0,0,0,0,1],
                [1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                [1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                [1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                [1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                [1,1,1,0,0,0,0,0,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,1,0],
                [0,1,1,0,0,0,0,1,1,1,1,1,0,0,0,0,1,1,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,1,0,0,1,0,0,0,0,0,1,1,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,1,0,1,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0],
                [0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0],
                [0,0,0,0,0,0,1,1,1,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0],]

# Definições de pontuações
scores = {(2, 8): 30, #1p da M1
          (2, 3): 20, # 2p da M1
          (0, 11): 20, # 1p da M2
          (14, 8): 30,  # 2p da M2 + 2p da M9
          (6, 3): 20,  # 1p da  M3
          (5, 13): 5, # 2p da M3
          (4, 9): 5, #3p da M3
          (20, 9): 5, #4p da M3
          (0, 6): 20, #1p da M4
          (6, 1): 20, #2p da M4
          (11, 10): 30, # M5
          (7, 12): 30, #Um jeito de fazer a M6
          (7, 10): 30, # Outro jeito de fazeer a M6
          (6, 11): 20, # M7
          (13, 20): 40, #M8
          (17, 13): 20, #1p da M9
          (13, 1): 40, # M10
          (18, 4): 30, #M11
          (23, 2): 30, #M12
          (22, 10): 20, #M13
          (6, 8): 5, #1p da M14
          (11, 1):10, #2p da M14
          (23, 7): 10, # 3p da M14
          (10, 12): 20, # 4p da M14
          (7, 22): 30, # 1p da M15
          (17, 23): 20, #2p da M15
          }

grid = []
queue = []
target_box = []
testAux = []
finalGrid = []
finish = False
antTarget = []
matrixTarget = []
matrixTargetSave = []
perm =[]
path = []
pathAux = []
firstAux = []
endbox = []
permLimit = 100
breakFlag = False
bg = pygame.image.load("submerged.JPEG")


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
        self.path = False
        self.r = 0
        self.b = 0
        self.g = 0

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

def creatGrid():
    global grid
    grid = []
    # Cria a grade
    for i in range(columns):
        arr = []
        for j in range(rows):
            new_box = Box(i, j)
            if (i, j) in scores:  # Verifica se está nas coordenadas de pontuação
                new_box.r, new_box.g, new_box.b = 0, 0, 0  # Define a cor verde
            arr.append(new_box)
        grid.append(arr)

    # Define os vizinhos
    for i in range(columns):
        for j in range(rows):
            grid[i][j].set_neighbours()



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



def initial():
    global antTarget
    global queue
    #print(" I Start", antTarget)
    grid[firstAux[0]][firstAux[1]].start = True
    grid[firstAux[0]][firstAux[1]].visited = True
    queue.append(grid[firstAux[0]][firstAux[1]])
    
    for i in range(columns):
            for j in range(rows):
                if(grid_estatic[j][i] == 1):
                    grid[i][j].wall = True
    
    antTarget = matrixTarget.pop(0)
    #print(" I target", antTarget)
    target_box = grid[antTarget[0]][antTarget[1]]
    target_box.target = True

   

def mountPrintGrid(pathGrid):
    for i in range(columns):
            for j in range(rows):
                if(grid_estatic[j][i] == 1):
                    grid[j][i].wall = True
    global finalGrid
    finalGrid = []
    for i in pathGrid:
        grid[i[1]][i[0]].path = True
        grid[i[1]][i[0]].r = COR_FIXA [0] # cor fixa[0] define o componente vermelho (R)
        grid[i[1]][i[0]].g = COR_FIXA [1] # cor fixa[1] define o componente verde (G)
        grid[i[1]][i[0]].b = COR_FIXA [2] # cor fixa[2] define o componente azul (B)
    for i in grid:
        testAux = []
        for j in i:
            if(j.start == True or (firstAux[0] == i and firstAux[1] == j)):
                testAux.append('i')
            elif(j.wall == True):
                testAux.append('w')
            elif(len(endbox) < 0):
                if(j.target == True  or (endbox[0] == i and endbox[1] == j)):
                    testAux.append('f')
            elif(j.path == True):
                testAux.append(['p' ,j.r, j.g, j.b])
            else:
                testAux.append('0')
        finalGrid.append(testAux)

def printGridPython():
    window.fill([255,255,255])
    window.blit(bg, (0, 0))
    global finalGrid
    for i in range(columns):
        for j in range(rows):
            box = grid[i][j]
            
            # Verifica se o ponto está na lista de scores e desenha com cor verde
            if (i, j) in scores:
                box.draw(window, (0, 0, 0, 0))  # Cor verde
            
            elif finalGrid[j][i] == 'i':
                box.draw(window, (0, 200, 200, 255))
            elif finalGrid[j][i] == 'w':
                box.draw(window, (90, 90, 90, 255))
            elif finalGrid[j][i] == 'f':
                box.draw(window, (200, 200, 0, 255))
            elif finalGrid[j][i][0] == 'p':
                box.draw(window, (finalGrid[j][i][1], finalGrid[j][i][2], finalGrid[j][i][3]))
            else:
                box.draw(window, (20, 20, 20, 50))
    
    for i in matrixTargetSave:
        grid[i[0]][i[1]].draw(window, (200, 200, 0, 255))

    pygame.display.flip()




def calculate_scores(points):
    total_score = 0
    print("Pontuação Inicial:", total_score)
    print("Pontos Passados:", points)
    for (x, y) in points:
        if (x, y) in scores:
            total_score += scores[(x, y)]
            print(f"Ponto ({x}, {y}) com pontuação {scores[(x, y)]}. Pontuação Total: {total_score}")
        else:
            print(f"Ponto ({x}, {y}) não encontrado no dicionário de pontuações.")
    return total_score


def get_selected_points():
    print("Pontos Selecionados:", matrixTargetSave)
    return matrixTargetSave





def show_final_score(total_score):
    messagebox.showinfo("Pontuação Final", f"A pontuação total é: {total_score}") #dlka




def Search():
    global queue
    searching = True
    findPath = False
    #print("queue",queue)
    while(searching):
        if len(queue) > 0:
            #print(len(queue))
            current_box = queue.pop(0)
            current_box.visited = True
            if current_box.target:
                current_box.target = False
                searching = False
                r = random.randrange(100,200,1)
                g = random.randrange(100,200,1)
                b = random.randrange(100,200,1)
                #print("enterTb")
                while not current_box.prior.start:
                    pathAux.append([current_box.prior.x, current_box.prior.y, r ,g ,b,200])
                    current_box = current_box.prior
                findPath = True 
            else:
                #print("enterNB")
                for neighbour in current_box.neighbours:
                    if not neighbour.queued and not neighbour.wall:
                        neighbour.queued = True
                        neighbour.prior = current_box
                        queue.append(neighbour)
        else:
            if searching:
                print("sem solucao")
                searching = False  


def continuosSearch():
    global queue
    global antTarget
    queue = []
    #print("Start", antTarget)
    grid[antTarget[0]][antTarget[1]].start = True
    grid[antTarget[0]][antTarget[1]].visited = True
    queue.append(grid[antTarget[0]][antTarget[1]])
    
    for i in range(columns):
            for j in range(rows):
                if(grid_estatic[j][i] == 1):
                    grid[i][j].wall = True
    
    antTarget = matrixTarget.pop(0)
    #print("Target", antTarget)
    target_box = grid[antTarget[0]][antTarget[1]]
    target_box.target = True

def configStates(): 
    notStarted = True
    startCount = 0
    target_box_set = False
    global firstAux
    global endbox
    global matrixTarget
    global matrixTargetSave
    window.fill([255,255,255]) 
    window.blit(bg, (0, 0))
    for i in range(columns):
        for j in range(rows):
            box = grid[i][j]
            box.draw(window,(20,20,20,50))

            
            if (i, j) in scores:
                box.draw(window, (0, 255, 0, 100))  # Desenha os pontos onde ele calcula a missão

            
            if box.wall or (grid_estatic[j][i] == 1):
                box.draw(window,(90,90,90,200)) 
                grid[i][j].wall = True
    while(notStarted):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEMOTION:
                i = pygame.mouse.get_pos()[0] // box_width
                j = pygame.mouse.get_pos()[1] // box_height
                if event.buttons[0] and (startCount < 2) and not grid[i][j].wall:
                    if(startCount == 0 ):
                        firstAux = [i, j]
                        grid[i][j].draw(window, (0, 200, 200, 255))
                        print("start", i , j)
                        startCount += 1
                    elif(startCount == 1 and (int(firstAux[0]) != int(i) and int(firstAux[1]) != int(j)) ):
                        endbox = [i, j]
                        print("end", i , j)
                        grid[i][j].draw(window, (0, 200, 200, 255))
                        startCount += 1
                if event.buttons[2] and not grid[i][j].wall:
                    addTarget = True
                    if(len(matrixTarget) != 0):
                        for k in matrixTarget:
                            if k[0] == i and k[1] == j:
                                addTarget = False
                        if(addTarget):
                            print("target", i , j)
                            matrixTarget.append([i, j])
                            grid[i][j].draw(window, (200, 200, 0, 255)) 
                            target_box_set = True
                    else:
                        print("target", i , j)
                        matrixTarget.append([i, j])
                        grid[i][j].draw(window, (200, 200, 0, 255)) 
                        target_box_set = True
            if event.type == pygame.KEYDOWN and target_box_set:
                if event.key == pygame.K_RETURN:
                    matrixTargetSave = matrixTarget
                    notStarted = False
                    print("started")
                    # Calcula e mostra a pontuação com base nos pontos selecionados
                    selected_points = get_selected_points()
                    total_score = calculate_scores(selected_points)
                    show_final_score(total_score)
        pygame.display.flip()



def main():
    creatGrid()
    global path
    global pathAux
    global matrixTarget
    first = True
    config = True
    countEtp = 0
    while True:
        if config:
            configStates()
            breakFunction(matrixTarget)            
            matrixTarget = list(perm.pop(0))
            matrixTarget.append(endbox)
            initial()
            config = False
        else:
            pygame.event.pump()
            Search()
            try:
                creatGrid()
                continuosSearch()
            except:
                if len(pathAux) < len(path) or first:
                    path = pathAux
                    first = False
                pathAux = []
                try:
                    matrixTarget = list(perm.pop(0))
                    matrixTarget.append(endbox)
                    creatGrid()
                    initial()
                except Exception as e:
                    # Aqui o caminho foi encontrado e desenhado na tela
                    creatGrid()
                    mountPrintGrid(path)
                    printGridPython()
                    
                    # Exibindo o caminho
                    pygame.display.flip()  # Atualiza a tela para garantir que a rota seja visível
                    pygame.time.wait(500)  # Espera para garantir que a rota seja visível

                    # Mantendo a tela visível até que o usuário feche a janela
                    while True:
                        for event in pygame.event.get():
                            if event.type == pygame.QUIT:
                                pygame.quit()
                                sys.exit()
                        pygame.display.flip()

                    # Calculando e exibindo a pontuação final após o caminho ser traçado e a tela ser mantida visível
                    total_score = calculate_scores(get_selected_points())  # Usar pontos selecionados reais
                    show_final_score(total_score)

                    # Salvando a imagem do resultado
                    t = time.localtime()
                    current_time = time.strftime(".\IMGopt\%H-%M-%S-MRAPIDO", t)
                    current_time += ".jpg"
                    pygame.image.save(window, current_time)
                    break

main()







for i in finalGrid:
    print(i)

while(True):
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
