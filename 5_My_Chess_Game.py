#{Importing Important Modules}***********************************************************
import pygame
from pygame.locals import *
import os

#{Pre-defined Functions}*****************************************************************
def loading_image(path,dimentions):
    path = os.getcwd().replace("\\","/")+"/Resources/"+path
    image = pygame.image.load(path)
    object_of_image=pygame.transform.scale(image,dimentions)
    return object_of_image

#{Important Game Variables}**************************************************************
Width_ogw, Height_ogw = 215, 216
Scale = 3
Size_of_game_window = [Width_ogw * Scale, Height_ogw * Scale]
Size_of_a_chess_pice = [Size_of_game_window[0]//8, Size_of_game_window[1]//8]
Game_window = pygame.display.set_mode((Size_of_game_window[0]+10,Size_of_game_window[1]+10))
mouse_input_given = [0,0]
first_time=True
first_time_the_SCPISMD=False
Current_Position = None
Next_Position = None
Chance_TW_FB = True
Black_king_in_Danger = False
White_king_in_Danger = False
#{Grid System}***************************************************************************
grid = []
for a_row in range(0,8):
    for a_column in range(0,8):
        grid.append(pygame.Rect(a_column*Size_of_a_chess_pice[0],a_row*Size_of_a_chess_pice[1],Size_of_a_chess_pice[0],Size_of_a_chess_pice[1]))
    

#{Game Objects}*************************************************************************
Chess_board_background = []
Chess_board_background.append(loading_image("chess_board.png",Size_of_game_window))
Chess_board_background.append(loading_image("chess_board2.png",Size_of_game_window))
choice_board = 0

List_of_Blacks = []
Black_rook = [loading_image("Black_rook.png",(Size_of_a_chess_pice)),pygame.Rect(grid[0].x,grid[0].y,Size_of_a_chess_pice[0],Size_of_a_chess_pice[1]),"ROOK","B"]
List_of_Blacks.append(Black_rook)
Black_knight = [loading_image("Black_knight.png",(Size_of_a_chess_pice)),pygame.Rect(grid[1].x,grid[1].y,Size_of_a_chess_pice[0],Size_of_a_chess_pice[1]),"KNIGHT","B"]
List_of_Blacks.append(Black_knight) 
Black_bishop = [loading_image("Black_bishop.png",(Size_of_a_chess_pice)),pygame.Rect(grid[2].x,grid[2].y,Size_of_a_chess_pice[0],Size_of_a_chess_pice[1]),"BISHOP","B"]
List_of_Blacks.append(Black_bishop) 
Black_king = [loading_image("Black_king.png",(Size_of_a_chess_pice)),pygame.Rect(grid[4].x,grid[4].y,Size_of_a_chess_pice[0],Size_of_a_chess_pice[1]),"KING","B"]
List_of_Blacks.append(Black_king) 
Black_queen = [loading_image("Black_queen.png",(Size_of_a_chess_pice)),pygame.Rect(grid[3].x,grid[3].y,Size_of_a_chess_pice[0],Size_of_a_chess_pice[1]),"QUEEN","B"]
List_of_Blacks.append(Black_queen) 
Black_bishop = [loading_image("Black_bishop.png",(Size_of_a_chess_pice)),pygame.Rect(grid[5].x,grid[5].y,Size_of_a_chess_pice[0],Size_of_a_chess_pice[1]),"BISHOP","B"]
List_of_Blacks.append(Black_bishop)
Black_knight = [loading_image("Black_knight.png",(Size_of_a_chess_pice)),pygame.Rect(grid[6].x,grid[6].y,Size_of_a_chess_pice[0],Size_of_a_chess_pice[1]),"KNIGHT","B"]
List_of_Blacks.append(Black_knight) 
Black_rook = [loading_image("Black_rook.png",(Size_of_a_chess_pice)),pygame.Rect(grid[7].x,grid[7].y,Size_of_a_chess_pice[0],Size_of_a_chess_pice[1]),"ROOK","B"]
List_of_Blacks.append(Black_rook) 

for x in range(0,8): 
    Black_pawn = [loading_image("Black_pawn.png",(Size_of_a_chess_pice)),pygame.Rect(grid[x+8].x,grid[x+8].y,Size_of_a_chess_pice[0],Size_of_a_chess_pice[1]),"PAWN","B"]
    List_of_Blacks.append(Black_pawn) 





List_of_Whites = []
White_rook = [loading_image("White_rook.png",(Size_of_a_chess_pice)),pygame.Rect(grid[56].x,grid[56].y,Size_of_a_chess_pice[0],Size_of_a_chess_pice[1]),"ROOK","W"]
List_of_Whites.append(White_rook)
White_knight = [loading_image("White_knight.png",(Size_of_a_chess_pice)),pygame.Rect(grid[56+1].x,grid[56+1].y,Size_of_a_chess_pice[0],Size_of_a_chess_pice[1]),"KNIGHT","W"]
List_of_Whites.append(White_knight) 
White_bishop = [loading_image("White_bishop.png",(Size_of_a_chess_pice)),pygame.Rect(grid[56+2].x,grid[56+2].y,Size_of_a_chess_pice[0],Size_of_a_chess_pice[1]),"BISHOP","W"]
List_of_Whites.append(White_bishop) 
White_king = [loading_image("White_king.png",(Size_of_a_chess_pice)),pygame.Rect(grid[56+3].x,grid[56+3].y,Size_of_a_chess_pice[0],Size_of_a_chess_pice[1]),"KING","W"]
List_of_Whites.append(White_king) 
White_queen = [loading_image("White_queen.png",(Size_of_a_chess_pice)),pygame.Rect(grid[56+4].x,grid[56+4].y,Size_of_a_chess_pice[0],Size_of_a_chess_pice[1]),"QUEEN","W"]
List_of_Whites.append(White_queen) 
White_bishop = [loading_image("White_bishop.png",(Size_of_a_chess_pice)),pygame.Rect(grid[56+5].x,grid[56+5].y,Size_of_a_chess_pice[0],Size_of_a_chess_pice[1]),"BISHOP","W"]
List_of_Whites.append(White_bishop)
White_knight = [loading_image("White_knight.png",(Size_of_a_chess_pice)),pygame.Rect(grid[56+6].x,grid[56+6].y,Size_of_a_chess_pice[0],Size_of_a_chess_pice[1]),"KNIGHT","W"]
List_of_Whites.append(White_knight) 
White_rook = [loading_image("White_rook.png",(Size_of_a_chess_pice)),pygame.Rect(grid[56+7].x,grid[56+7].y,Size_of_a_chess_pice[0],Size_of_a_chess_pice[1]),"ROOK","W"]
List_of_Whites.append(White_rook) 
for x in range(0,8): 
    White_pawn = [loading_image("White_pawn.png",(Size_of_a_chess_pice)),pygame.Rect(grid[x+48].x,grid[x+48].y,Size_of_a_chess_pice[0],Size_of_a_chess_pice[1]),"PAWN","W"]
    List_of_Whites.append(White_pawn) 


All_Chess_pices=List_of_Blacks+List_of_Whites




Selected_chess_pice = List_of_Blacks[5]

#{Color Codes}***************************************************************************
White=(255,255,255)
Black=(0,0,0)
Red=(225,0,0)
Blue=(0,0,225)
Green=(112,225,0)
Yellow=(255,255,0)

#{Other User defined Functions}**********************************************************
def update_screen():
    pygame.display.update()

def Titling(titltext):
    pygame.display.set_caption(titltext)






def display(mouse_position):
    global first_time
    global mouse_input_given
    global Current_Position
    if Chance_TW_FB:
        BGcolor = White
    elif not Chance_TW_FB:
        BGcolor = Black
    Game_window.fill(BGcolor)
    Game_window.blit(Chess_board_background[choice_board],(0,0))
    for a_bc in All_Chess_pices:
        if (a_bc[2] == "KING" and (Black_king_in_Danger or White_king_in_Danger)):
            if a_bc == Selected_chess_pice:
                if first_time:
                    first_time=False
                    mouse_position[0],mouse_position[1]=Selected_chess_pice[1].x,Selected_chess_pice[1].y
                if a_bc[3] == "B" and Black_king_in_Danger:
                    Danger_box = pygame.Rect(a_bc[1].x+3,a_bc[1].y,a_bc[1].width+1,a_bc[1].height)
                    pygame.draw.rect(Game_window,Red,Danger_box)
                if a_bc[3] == "W" and White_king_in_Danger:
                    Danger_box = pygame.Rect(a_bc[1].x+3,a_bc[1].y,a_bc[1].width+1,a_bc[1].height)
                    pygame.draw.rect(Game_window,Red,Danger_box)
                Game_window.blit(a_bc[0],(mouse_position))

            else:
                if a_bc[3] == "B" and Black_king_in_Danger:
                    Danger_box = pygame.Rect(a_bc[1].x+3,a_bc[1].y,a_bc[1].width+1,a_bc[1].height)
                    pygame.draw.rect(Game_window,Red,Danger_box)
                if a_bc[3] == "W" and White_king_in_Danger:
                    Danger_box = pygame.Rect(a_bc[1].x+3,a_bc[1].y,a_bc[1].width+1,a_bc[1].height)
                    pygame.draw.rect(Game_window,Red,Danger_box)
                Game_window.blit(a_bc[0],(a_bc[1].x,a_bc[1].y))
            
        else:
            if a_bc == Selected_chess_pice:
                if first_time:
                    first_time=False
                    mouse_position[0],mouse_position[1]=Selected_chess_pice[1].x,Selected_chess_pice[1].y
                Game_window.blit(a_bc[0],(mouse_position))
            else:
                Game_window.blit(a_bc[0],(a_bc[1].x,a_bc[1].y))
        
    Selected_chess_pice[1].x,Selected_chess_pice[1].y=mouse_position[0],mouse_position[1]


    
    
def mouse_input():
    mx, my = pygame.mouse.get_pos()
    return [mx, my]
def CTSOTFTS():
    Frams_per_sec = 60
    clock=pygame.time.Clock()
    clock.tick(Frams_per_sec)
    
def correct_mouse_input(mouse_input_given):
    mouse_input_given[0] += Size_of_a_chess_pice[0]//2
    mouse_input_given[1] += Size_of_a_chess_pice[1]//2
    example_rect = pygame.Rect(mouse_input_given[0],mouse_input_given[1],1,1)
    for a_box in grid:
        if example_rect.colliderect(a_box):
            if a_box.x == 0 * Size_of_a_chess_pice[1]:
                return [a_box.x,a_box.y]
            return [a_box.x,a_box.y]
    return mouse_input_given

take_mouse_input = False

def Delete_the_dead_pice(mouse_input_give):
    global mouse_input_given
    global Current_Position
    global Chance_TW_FB
    for a_chess_pice in All_Chess_pices:
        if not a_chess_pice == Selected_chess_pice:
            if a_chess_pice[1].x == mouse_input_give[0] and a_chess_pice[1].y == mouse_input_give[1]:
                if Selected_chess_pice[3] == a_chess_pice[3]:
                    mouse_input_given = Current_Position
                    Chance_TW_FB = not Chance_TW_FB
                elif not Selected_chess_pice[3] == a_chess_pice[3]:
                    All_Chess_pices.remove(a_chess_pice)
                    return True
                
        else:
            continue

def Delete_the_dead_pice_try(mouse_input_give):
    for a_chess_pice in All_Chess_pices:
        if not a_chess_pice == Selected_chess_pice:
            if a_chess_pice[1].x == mouse_input_give[0] and a_chess_pice[1].y == mouse_input_give[1]:
                return True
        else:
            continue


def Movement_control(Type_of_Chess_pice):
    global first_time_the_SCPISMD
    global Chance_TW_FB
    global mouse_input_given
    global Current_Position
    global Next_Position
    first_time_the_SCPISMD = not first_time_the_SCPISMD
    if Current_Position==Next_Position:
        mouse_input_given = Current_Position
        Next_Position=Current_Position

    else:
        if Type_of_Chess_pice[2] == "ROOK":
            if Current_Position[0]==Next_Position[0] or Current_Position[1]==Next_Position[1]:
                Chance_TW_FB = not Chance_TW_FB
            else:
                mouse_input_given = Current_Position
                Next_Position=Current_Position

        if Type_of_Chess_pice[2] == "KNIGHT":
            if Current_Position[0]-80 == Next_Position[0] and Current_Position[1]-81-81 == Next_Position[1]:
                Chance_TW_FB = not Chance_TW_FB
            elif Current_Position[0]-80-80 == Next_Position[0] and Current_Position[1]-81 == Next_Position[1]:
                Chance_TW_FB = not Chance_TW_FB
            elif Current_Position[0]+80 == Next_Position[0] and Current_Position[1]-81-81 == Next_Position[1]:
                Chance_TW_FB = not Chance_TW_FB
            elif Current_Position[0]+80+80 == Next_Position[0] and Current_Position[1]-81 == Next_Position[1]:
                Chance_TW_FB = not Chance_TW_FB
            elif Current_Position[0]-80-80 == Next_Position[0] and Current_Position[1]+81 == Next_Position[1]:
                Chance_TW_FB = not Chance_TW_FB
            elif Current_Position[0]-80 == Next_Position[0] and Current_Position[1]+81+81 == Next_Position[1]:
                Chance_TW_FB = not Chance_TW_FB
            elif Current_Position[0]+80+80 == Next_Position[0] and Current_Position[1]+81 == Next_Position[1]:
                Chance_TW_FB = not Chance_TW_FB
            elif Current_Position[0]+80 == Next_Position[0] and Current_Position[1]+81+81 == Next_Position[1]:
                Chance_TW_FB = not Chance_TW_FB
            else:
                mouse_input_given = Current_Position
                Next_Position=Current_Position

        if Type_of_Chess_pice[2] == "BISHOP":
            DOD1=(Current_Position[0]-Next_Position[0])//80
            DOD2=(Current_Position[1]-Next_Position[1])//81
            if DOD1 == DOD2:
                Chance_TW_FB = not Chance_TW_FB
            elif DOD1 == (0-DOD2):
                Chance_TW_FB = not Chance_TW_FB
            else:
                mouse_input_given = Current_Position
                Next_Position=Current_Position

        if Type_of_Chess_pice[2] == "KING":
            if Current_Position[0]==Next_Position[0] and Current_Position[1]-81==Next_Position[1]:
                Chance_TW_FB = not Chance_TW_FB
            elif Current_Position[0]==Next_Position[0] and Current_Position[1]+81==Next_Position[1]:
                Chance_TW_FB = not Chance_TW_FB
            elif Current_Position[1]==Next_Position[1] and Current_Position[0]+80==Next_Position[0]:
                Chance_TW_FB = not Chance_TW_FB
            elif Current_Position[1]==Next_Position[1] and Current_Position[0]-80==Next_Position[0]:
                Chance_TW_FB = not Chance_TW_FB
            elif Current_Position[0]+80==Next_Position[0] and Current_Position[1]-81==Next_Position[1]:
                Chance_TW_FB = not Chance_TW_FB
            elif Current_Position[0]-80==Next_Position[0] and Current_Position[1]-81==Next_Position[1]:
                Chance_TW_FB = not Chance_TW_FB
            elif Current_Position[1]+81==Next_Position[1] and Current_Position[0]+80==Next_Position[0]:
                Chance_TW_FB = not Chance_TW_FB
            elif Current_Position[1]+81==Next_Position[1] and Current_Position[0]-80==Next_Position[0]:
                Chance_TW_FB = not Chance_TW_FB
            else:
                mouse_input_given=Current_Position
                Next_Position=Current_Position

        if Type_of_Chess_pice[2] == "QUEEN":
            DOD1=(Current_Position[0]-Next_Position[0])//80
            DOD2=(Current_Position[1]-Next_Position[1])//81
            if DOD1 == DOD2:
                Chance_TW_FB = not Chance_TW_FB
            elif DOD1 == (0-DOD2):
                Chance_TW_FB = not Chance_TW_FB
            elif Current_Position[0]==Next_Position[0] or Current_Position[1]==Next_Position[1]:
                Chance_TW_FB = not Chance_TW_FB
            else:
                mouse_input_given = Current_Position
                Next_Position=Current_Position

        if Type_of_Chess_pice[2] == "PAWN":
            Type_of_pawn = Type_of_Chess_pice[3]
            if Type_of_pawn == "B":
                if Delete_the_dead_pice_try(Next_Position) and Current_Position[1]+81==Next_Position[1] and (Current_Position[0]-80==Next_Position[0] or Current_Position[0]+80==Next_Position[0]):
                    Chance_TW_FB = not Chance_TW_FB
                elif Current_Position[0]==Next_Position[0] and Current_Position[1]+81==Next_Position[1] and not (Delete_the_dead_pice_try([Current_Position[0],Next_Position[1]])):
                    Chance_TW_FB = not Chance_TW_FB
                elif Current_Position[0]==Next_Position[0] and Current_Position[1]+162==Next_Position[1] and Current_Position[1]==81*1 and not (Delete_the_dead_pice_try([Current_Position[0],Next_Position[1]])):
                    Chance_TW_FB = not Chance_TW_FB
                else:
                    mouse_input_given=Current_Position
                    Next_Position=Current_Position
            if Type_of_pawn == "W":
                if Delete_the_dead_pice_try(Next_Position) and Current_Position[1]-81==Next_Position[1] and (Current_Position[0]-80==Next_Position[0] or Current_Position[0]+80==Next_Position[0]):
                    Chance_TW_FB = not Chance_TW_FB
                elif (Current_Position[0]==Next_Position[0] and Current_Position[1]-81==Next_Position[1]) and not (Delete_the_dead_pice_try([Current_Position[0],Next_Position[1]])):
                    Chance_TW_FB = not Chance_TW_FB
                elif Current_Position[0]==Next_Position[0] and Current_Position[1]-162==Next_Position[1] and Current_Position[1]==81*6 and not (Delete_the_dead_pice_try([Current_Position[0],Next_Position[1]])):
                    Chance_TW_FB = not Chance_TW_FB
                else:
                    mouse_input_given=Current_Position
                    Next_Position=Current_Position

def Winner(King_Who_Won):
    if King_Who_Won == "WHITE":
        Game_window.fill(White)
        New_White_king = loading_image("White_king.png",(200,200))
        White_king_Winning_text = loading_image("White_victory.png",(600,100))
        Game_window.blit(New_White_king,(Size_of_game_window[0]//2-100,100))
        Game_window.blit(White_king_Winning_text,(Size_of_game_window[0]//2-300,300))
        update_screen()
        pygame.time.delay(5000)
    if King_Who_Won == "BLACK":
        Game_window.fill(White)
        New_Black_king = loading_image("Black_king.png",(200,200))
        Black_king_Winning_text = loading_image("Black_victory.png",(600,100))
        Game_window.blit(New_Black_king,(Size_of_game_window[0]//2-100,100))
        Game_window.blit(Black_king_Winning_text,(Size_of_game_window[0]//2-300,300))
        update_screen()
        pygame.time.delay(5000)



def Movement_control_try(Type_of_Chess_pice,Present,Future):
    if Type_of_Chess_pice[2] == "ROOK":
        if Present[0]==Future[0] or Present[1]==Future[1]:
            return True
        else:
            return False

    if Type_of_Chess_pice[2] == "KNIGHT":
        if Present[0]-80 == Future[0] and Present[1]-81-81 == Future[1]:
            return True
        elif Present[0]-80-80 == Future[0] and Present[1]-81 == Future[1]:
            return True

        elif Present[0]+80 == Future[0] and Present[1]-81-81 == Future[1]:
            return True
        elif Present[0]+80+80 == Future[0] and Present[1]-81 == Future[1]:
            return True
        elif Present[0]-80-80 == Future[0] and Present[1]+81 == Future[1]:
            return True
            
        elif Present[0]-80 == Future[0] and Present[1]+81+81 == Future[1]:
            return True
            
        elif Present[0]+80+80 == Future[0] and Present[1]+81 == Future[1]:
            return True
            
        elif Present[0]+80 == Future[0] and Present[1]+81+81 == Future[1]:
            return True
            
        else:
            return False

    if Type_of_Chess_pice[2] == "BISHOP":
        DOD1=(Present[0]-Future[0])//80
        DOD2=(Present[1]-Future[1])//81
        if DOD1 == DOD2:
            return True
        elif DOD1 == (0-DOD2):
            return True
        else:
            return False
    if Type_of_Chess_pice[2] == "KING":
        if Present[0]==Future[0] and Present[1]-81==Future[1]:
            return True
        elif Present[0]==Future[0] and Present[1]+81==Future[1]:
            return True
        elif Present[1]==Future[1] and Present[0]+80==Future[0]:
            return True
        elif Present[1]==Future[1] and Present[0]-80==Future[0]:
            return True
        elif Present[0]+80==Future[0] and Present[1]-81==Future[1]:
            return True
        elif Present[0]-80==Future[0] and Present[1]-81==Future[1]:
            return True
        elif Present[1]+81==Future[1] and Present[0]+80==Future[0]:
            return True
        elif Present[1]+81==Future[1] and Present[0]-80==Future[0]:
            return True
        else:
            return False
    if Type_of_Chess_pice[2] == "QUEEN":
        DOD1=(Present[0]-Future[0])//80
        DOD2=(Present[1]-Future[1])//81
        if DOD1 == DOD2:
            return True
        elif DOD1 == (0-DOD2):
            return True
        elif Present[0]==Future[0] or Present[1]==Future[1]:
            return True 
        else:
            return False
    if Type_of_Chess_pice[2] == "PAWN":
        Type_of_pawn = Type_of_Chess_pice[3]
        if Type_of_pawn == "B":
            if Delete_the_dead_pice_try(Future) and Present[1]+81==Future[1] and (Present[0]-80==Future[0] or Present[0]+80==Future[0]):
                return True
            elif Present[0]==Future[0] and Present[1]+81==Future[1]:
                return True
            elif Present[0]==Future[0] and Present[1]+162==Future[1] and Present[1]==81*1:
                return True
            else:
                return False
        if Type_of_pawn == "W":
            if Delete_the_dead_pice_try(Future) and Present[1]-81==Future[1] and (Present[0]-80==Future[0] or Present[0]+80==Future[0]):
                return True
            elif Present[0]==Future[0] and Present[1]-81==Future[1]:
                return True
            elif Present[0]==Future[0] and Present[1]-162==Future[1] and Present[1]==81*6:
                return True
            else:
                return False












def Are_the_kings_in_check():
    global Black_king_in_Danger
    global White_king_in_Danger
    White_K = All_Chess_pices[All_Chess_pices.index(White_king)]
    Black_K = All_Chess_pices[All_Chess_pices.index(Black_king)]
    # os.system("cls")
    list_of_black_check = []
    list_of_white_check = []
    for a_chess_pice in All_Chess_pices:
        if a_chess_pice == White_K or a_chess_pice == Black_K:
            continue
        else:
            The_cpp = correct_mouse_input([a_chess_pice[1].x,a_chess_pice[1].y])
            if a_chess_pice[3] == "W":
                The_Kp = correct_mouse_input([Black_K[1].x,Black_K[1].y])
            if a_chess_pice[3] == "B":
                The_Kp = correct_mouse_input([White_K[1].x,White_K[1].y])
            update_screen()
            if (Movement_control_try(a_chess_pice,The_cpp,The_Kp)) and (list_of_all_possiable_moves_try(a_chess_pice,The_cpp,The_Kp)):
                if a_chess_pice[3] == "W":
                    list_of_black_check.append(True)
                if a_chess_pice[3] == "B":
                    list_of_white_check.append(True)
    if True in list_of_black_check:
        Black_king_in_Danger = True
    else:
        Black_king_in_Danger = False
    if True in list_of_white_check:
        White_king_in_Danger = True
    else:
        White_king_in_Danger = False
                

def list_of_all_possiable_moves(scp):
    global Current_Position
    global Next_Position
    Type_of_scp=scp[2]
    if Type_of_scp=="ROOK":
        if Current_Position[0]==Next_Position[0]:
            Difference_b_c_n=Current_Position[1]-Next_Position[1]
            no_of_boxes_b=Difference_b_c_n//81
            if no_of_boxes_b==1 or no_of_boxes_b==-1:
                return True
            if no_of_boxes_b==0:
                return True
            else:
                x=0
                if 0>no_of_boxes_b:
                    while True:
                        x-=1
                        if x==no_of_boxes_b:
                            return True
                        else:
                            if Delete_the_dead_pice_try([Current_Position[0],Current_Position[1]-(x*81)]):
                                return False
                if 0<no_of_boxes_b:
                    while True:
                        x+=1
                        if x==no_of_boxes_b:
                            return True
                        else:
                            if Delete_the_dead_pice_try([Current_Position[0],Current_Position[1]-(x*81)]):
                                return False
        if Current_Position[1]==Next_Position[1]:
            Difference_b_c_n=Current_Position[0]-Next_Position[0]
            no_of_boxes_b=Difference_b_c_n//80
            if no_of_boxes_b==1 or no_of_boxes_b==-1:
                return True
            if no_of_boxes_b==0:
                return True
            else:
                x=0
                if 0>no_of_boxes_b:
                    while True:
                        x-=1
                        if x==no_of_boxes_b:
                            return True
                        else:
                            if Delete_the_dead_pice_try([Current_Position[0]-(x*80),Current_Position[1]]):
                                return False
                if 0<no_of_boxes_b:
                    while True:
                        x+=1
                        if x==no_of_boxes_b:
                            return True
                        else:
                            if Delete_the_dead_pice_try([Current_Position[0]-(x*80),Current_Position[1]]):
                                return False
    if Type_of_scp=="KNIGHT":
        return True
    if Type_of_scp=="BISHOP":
        DOD1=(Current_Position[0]-Next_Position[0])//80
        DOD2=(Current_Position[1]-Next_Position[1])//81
        if DOD1==0 and DOD2==0:
            return True
        if DOD1==1 and DOD2==1:
            return True
        if DOD1 == DOD2:
            difference=DOD2
            x=0
            if x>difference:
                while True:
                    x-=1
                    if x==difference:
                        return True
                    else:
                        if Delete_the_dead_pice_try([Current_Position[0]-(x*80),Current_Position[1]-(x*81)]):
                            return False
            if x<difference:
                while True:
                    x+=1
                    if x==difference:
                        return True
                    else:
                        if Delete_the_dead_pice_try([Current_Position[0]-(x*80),Current_Position[1]-(x*81)]):
                            return False
        if DOD1 == (0-DOD2):
            difference=DOD2
            x=0
            if x>difference:
                # left Downwards
                while True:
                    x-=1
                    if x==difference:
                        return True
                    else:
                        if Delete_the_dead_pice_try([Current_Position[0]+(x*80),Current_Position[1]-(x*81)]):
                            return False
            if x<difference:
                # right upwards
                while True:
                    x+=1
                    if x==difference:
                        return True
                    else:
                        if Delete_the_dead_pice_try([Current_Position[0]+(x*80),Current_Position[1]-(x*81)]):
                            return False
    if Type_of_scp=="KING":
        return True
    if Type_of_scp=="QUEEN":        
        if Current_Position[0]==Next_Position[0]:
            Difference_b_c_n=Current_Position[1]-Next_Position[1]
            no_of_boxes_b=Difference_b_c_n//81
            if no_of_boxes_b==1 or no_of_boxes_b==-1:
                return True
            if no_of_boxes_b==0:
                return True
            else:
                x=0
                if 0>no_of_boxes_b:
                    while True:
                        x-=1
                        if x==no_of_boxes_b:
                            return True
                        else:
                            if Delete_the_dead_pice_try([Current_Position[0],Current_Position[1]-(x*81)]):
                                return False
                if 0<no_of_boxes_b:
                    while True:
                        x+=1
                        if x==no_of_boxes_b:
                            return True
                        else:
                            if Delete_the_dead_pice_try([Current_Position[0],Current_Position[1]-(x*81)]):
                                return False
        if Current_Position[1]==Next_Position[1]:
            Difference_b_c_n=Current_Position[0]-Next_Position[0]
            no_of_boxes_b=Difference_b_c_n//80
            if no_of_boxes_b==1 or no_of_boxes_b==-1:
                return True
            if no_of_boxes_b==0:
                return True
            else:
                x=0
                if 0>no_of_boxes_b:
                    while True:
                        x-=1
                        if x==no_of_boxes_b:
                            return True
                        else:
                            if Delete_the_dead_pice_try([Current_Position[0]-(x*80),Current_Position[1]]):
                                return False
                if 0<no_of_boxes_b:
                    while True:
                        x+=1
                        if x==no_of_boxes_b:
                            return True
                        else:
                            if Delete_the_dead_pice_try([Current_Position[0]-(x*80),Current_Position[1]]):
                                return False
           
        DOD1=(Current_Position[0]-Next_Position[0])//80
        DOD2=(Current_Position[1]-Next_Position[1])//81
        if DOD1==0 and DOD2==0:
            return True
        if DOD1==1 and DOD2==1:
            return True
        if DOD1 == DOD2:
            difference=DOD2
            x=0
            if x>difference:
                while True:
                    x-=1
                    if x==difference:
                        return True
                    else:
                        if Delete_the_dead_pice_try([Current_Position[0]-(x*80),Current_Position[1]-(x*81)]):
                            return False
            if x<difference:
                while True:
                    x+=1
                    if x==difference:
                        return True
                    else:
                        if Delete_the_dead_pice_try([Current_Position[0]-(x*80),Current_Position[1]-(x*81)]):
                            return False
        if DOD1 == (0-DOD2):
            difference=DOD2
            x=0
            if x>difference:
                # left Downwards
                while True:
                    x-=1
                    if x==difference:
                        return True
                    else:
                        if Delete_the_dead_pice_try([Current_Position[0]+(x*80),Current_Position[1]-(x*81)]):
                            return False
            if x<difference:
                # right upwards
                while True:
                    x+=1
                    if x==difference:
                        return True
                    else:
                        if Delete_the_dead_pice_try([Current_Position[0]+(x*80),Current_Position[1]-(x*81)]):
                            return False
    if Type_of_scp=="PAWN":
        return True

def list_of_all_possiable_moves_try(scp,Cposition,Nposition):
    Type_of_scp=scp[2]
    if Type_of_scp=="ROOK":
        if Cposition[0]==Nposition[0]:
            Difference_b_c_n=Cposition[1]-Nposition[1]
            no_of_boxes_b=Difference_b_c_n//81
            if no_of_boxes_b==1 or no_of_boxes_b==-1:
                return True
            if no_of_boxes_b==0:
                return True
            else:
                x=0
                if 0>no_of_boxes_b:
                    while True:
                        x-=1
                        if x==no_of_boxes_b:
                            return True
                        else:
                            if Delete_the_dead_pice_try([Cposition[0],Cposition[1]-(x*81)]):
                                return False
                if 0<no_of_boxes_b:
                    while True:
                        x+=1
                        if x==no_of_boxes_b:
                            return True
                        else:
                            if Delete_the_dead_pice_try([Cposition[0],Cposition[1]-(x*81)]):
                                return False
        if Cposition[1]==Nposition[1]:
            Difference_b_c_n=Cposition[0]-Nposition[0]
            no_of_boxes_b=Difference_b_c_n//80
            if no_of_boxes_b==1 or no_of_boxes_b==-1:
                return True
            if no_of_boxes_b==0:
                return True
            else:
                x=0
                if 0>no_of_boxes_b:
                    while True:
                        x-=1
                        if x==no_of_boxes_b:
                            return True
                        else:
                            if Delete_the_dead_pice_try([Cposition[0]-(x*80),Cposition[1]]):
                                return False
                if 0<no_of_boxes_b:
                    while True:
                        x+=1
                        if x==no_of_boxes_b:
                            return True
                        else:
                            if Delete_the_dead_pice_try([Cposition[0]-(x*80),Cposition[1]]):
                                return False
    if Type_of_scp=="KNIGHT":
        return True
    if Type_of_scp=="BISHOP":
        DOD1=(Cposition[0]-Nposition[0])//80
        DOD2=(Cposition[1]-Nposition[1])//81
        if DOD1==0 and DOD2==0:
            return True
        if DOD1==1 and DOD2==1:
            return True
        if DOD1 == DOD2:
            difference=DOD2
            x=0
            if x>difference:
                while True:
                    x-=1
                    if x==difference:
                        return True
                    else:
                        if Delete_the_dead_pice_try([Cposition[0]-(x*80),Cposition[1]-(x*81)]):
                            return False
            if x<difference:
                while True:
                    x+=1
                    if x==difference:
                        return True
                    else:
                        if Delete_the_dead_pice_try([Cposition[0]-(x*80),Cposition[1]-(x*81)]):
                            return False
        if DOD1 == (0-DOD2):
            difference=DOD2
            x=0
            if x>difference:
                # left Downwards
                while True:
                    x-=1
                    if x==difference:
                        return True
                    else:
                        if Delete_the_dead_pice_try([Cposition[0]+(x*80),Cposition[1]-(x*81)]):
                            return False
            if x<difference:
                # right upwards
                while True:
                    x+=1
                    if x==difference:
                        return True
                    else:
                        if Delete_the_dead_pice_try([Cposition[0]+(x*80),Cposition[1]-(x*81)]):
                            return False
    if Type_of_scp=="KING":
        return True
    if Type_of_scp=="QUEEN":        
        if Cposition[0]==Nposition[0]:
            Difference_b_c_n=Cposition[1]-Nposition[1]
            no_of_boxes_b=Difference_b_c_n//81
            if no_of_boxes_b==1 or no_of_boxes_b==-1:
                return True
            if no_of_boxes_b==0:
                return True
            else:
                x=0
                if 0>no_of_boxes_b:
                    while True:
                        x-=1
                        if x==no_of_boxes_b:
                            return True
                        else:
                            if Delete_the_dead_pice_try([Cposition[0],Cposition[1]-(x*81)]):
                                return False
                if 0<no_of_boxes_b:
                    while True:
                        x+=1
                        if x==no_of_boxes_b:
                            return True
                        else:
                            if Delete_the_dead_pice_try([Cposition[0],Cposition[1]-(x*81)]):
                                return False
        if Cposition[1]==Nposition[1]:
            Difference_b_c_n=Cposition[0]-Nposition[0]
            no_of_boxes_b=Difference_b_c_n//80
            if no_of_boxes_b==1 or no_of_boxes_b==-1:
                return True
            if no_of_boxes_b==0:
                return True
            else:
                x=0
                if 0>no_of_boxes_b:
                    while True:
                        x-=1
                        if x==no_of_boxes_b:
                            return True
                        else:
                            if Delete_the_dead_pice_try([Cposition[0]-(x*80),Cposition[1]]):
                                return False
                if 0<no_of_boxes_b:
                    while True:
                        x+=1
                        if x==no_of_boxes_b:
                            return True
                        else:
                            if Delete_the_dead_pice_try([Cposition[0]-(x*80),Cposition[1]]):
                                return False
           
        DOD1=(Cposition[0]-Nposition[0])//80
        DOD2=(Cposition[1]-Nposition[1])//81
        if DOD1==0 and DOD2==0:
            return True
        if DOD1==1 and DOD2==1:
            return True
        if DOD1 == DOD2:
            difference=DOD2
            x=0
            if x>difference:
                while True:
                    x-=1
                    if x==difference:
                        return True
                    else:
                        if Delete_the_dead_pice_try([Cposition[0]-(x*80),Cposition[1]-(x*81)]):
                            return False
            if x<difference:
                while True:
                    x+=1
                    if x==difference:
                        return True
                    else:
                        if Delete_the_dead_pice_try([Cposition[0]-(x*80),Cposition[1]-(x*81)]):
                            return False
        if DOD1 == (0-DOD2):
            difference=DOD2
            x=0
            if x>difference:
                # left Downwards
                while True:
                    x-=1
                    if x==difference:
                        return True
                    else:
                        if Delete_the_dead_pice_try([Cposition[0]+(x*80),Cposition[1]-(x*81)]):
                            return False
            if x<difference:
                # right upwards
                while True:
                    x+=1
                    if x==difference:
                        return True
                    else:
                        if Delete_the_dead_pice_try([Cposition[0]+(x*80),Cposition[1]-(x*81)]):
                            return False
    if Type_of_scp=="PAWN":
        return True








#{Main Function}*************************************************************************
def main():
    os.system("cls")
    game_over = False
    global take_mouse_input
    global mouse_input_given
    global Selected_chess_pice
    global All_Chess_pices
    global first_time_the_SCPISMD
    global Current_Position
    global Next_Position
    global Chance_TW_FB
    while not game_over:
        CTSOTFTS()
        Titling("CHESS")
        update_screen()
        if take_mouse_input:
            mouse_input_given = mouse_input()
            mouse_input_given[0] -= Size_of_a_chess_pice[0]//2
            mouse_input_given[1] -= Size_of_a_chess_pice[1]//2
        display(mouse_input_given)
        update_screen()
        if not Black_king in All_Chess_pices:
            pygame.time.delay(1000)
            Winner("WHITE")
            game_over = True
        if not White_king in All_Chess_pices:
            pygame.time.delay(1000)
            Winner("BLACK")
            game_over = True
        mouse_location = mouse_input()
        mouse_rectangle = pygame.Rect(mouse_location[0],mouse_location[1],1,1)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == MOUSEBUTTONDOWN:
                for a_chess_pice in All_Chess_pices:
                    if mouse_rectangle.colliderect(a_chess_pice[1]):
                        if Chance_TW_FB and a_chess_pice[3] == "W":
                            Selected_chess_pice=a_chess_pice
                            if not first_time_the_SCPISMD:
                                first_time_the_SCPISMD = True
                                Current_Position = correct_mouse_input([Selected_chess_pice[1].x,Selected_chess_pice[1].y])
                                
                            Selected_chess_pice_index = All_Chess_pices.index(a_chess_pice)
                            All_Chess_pices[len(All_Chess_pices)-1],All_Chess_pices[Selected_chess_pice_index]=All_Chess_pices[Selected_chess_pice_index],All_Chess_pices[len(All_Chess_pices)-1]
                            take_mouse_input = True	
                        if not Chance_TW_FB and a_chess_pice[3] == "B":
                            Selected_chess_pice=a_chess_pice
                            if not first_time_the_SCPISMD:
                                first_time_the_SCPISMD = True
                                Current_Position = correct_mouse_input([Selected_chess_pice[1].x,Selected_chess_pice[1].y])
                            Selected_chess_pice_index = All_Chess_pices.index(a_chess_pice)
                            All_Chess_pices[len(All_Chess_pices)-1],All_Chess_pices[Selected_chess_pice_index]=All_Chess_pices[Selected_chess_pice_index],All_Chess_pices[len(All_Chess_pices)-1]
                            take_mouse_input = True	
            if event.type == MOUSEBUTTONUP and first_time_the_SCPISMD:
                Next_Position = correct_mouse_input([Selected_chess_pice[1].x,Selected_chess_pice[1].y])
                mouse_input_given=correct_mouse_input(mouse_input_given)
                Movement_control(Selected_chess_pice)
                if not list_of_all_possiable_moves(Selected_chess_pice):
                    mouse_input_given=Current_Position
                    Chance_TW_FB = not Chance_TW_FB
                Delete_the_dead_pice(mouse_input_given)
                update_screen()
                if (not Black_king in All_Chess_pices) or (not White_king in All_Chess_pices):
                    pass
                else:
                    Are_the_kings_in_check()
                take_mouse_input = False
    pygame.quit()
    os.system("exit")
if __name__ == "__main__":
    main()