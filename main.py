import pygame
import mouse 
from pieces import Pawn, Rook, Knight, King, Queen, Bishop
from board import draw_board #import function that draws the board in main

pieces = [
    Pawn("white", 6, 0),
    Pawn("white", 6, 1),
    Pawn("white", 6, 2),
    Pawn("white", 6, 3),
    Pawn("white", 6, 4),
    Pawn("white", 6, 5),
    Pawn("white", 6, 6),
    Pawn("white", 6, 7),
    Pawn("black", 1, 0),
    Pawn("black", 1, 1),
    Pawn("black", 1, 2),
    Pawn("black", 1, 3),
    Pawn("black", 1, 4),
    Pawn("black", 1, 5),
    Pawn("black", 1, 6),
    Pawn("black", 1, 7),
    Rook("white", 7, 0),
    Rook("black", 0, 0),
    Knight("white", 7, 1),
    Knight("black", 0, 1), 
    King("white", 7, 4),
    King("black", 0, 4),
    Queen("white", 7, 3),
    Queen("black", 0, 3),
    Bishop("white", 7, 2), 
    Bishop("black", 0, 2), 
    Rook("white", 7, 7),
    Rook("black", 0, 7),
    Knight("white", 7, 6),
    Knight("black", 0, 6), 
    Bishop("white", 7, 5), 
    Bishop("black", 0, 5) 
 ]

def place_pieces(screen, pieces): #function to loop the pieces and display at once
    for piece in pieces: 
        row = piece.row * 100 #take the x * 100 because of the squares
        column = piece.column * 100 #take the y * 100 because of the squares
        screen.blit(piece.image, (row, column)) #for each of the pieces image take that, the x, and y and display

def clicked_pieces(event, pieces): 
         if event.type == pygame.MOUSEBUTTONDOWN:
                for piece in pieces: 
                    pos = pygame.mouse.get_pos()
                    clicked_row = pos[0] // 100
                    clicked_col = pos[1] // 100
                    if clicked_row == piece.row and clicked_col == piece.column:
                        save = piece 
                        selected_piece(event, save)
                    else:
                        save = None 
                      

def selected_piece(event, save): 
     print(save)
     return 
                   

if __name__ == "__main__": #want to just excute the file within the block
    screen = pygame.display.set_mode((800, 800)) #Set the display outside draw in order to call screen 
    save = None

    draw_board(screen) #call to draw the board 
    running = True #set running to be true
    while running: #while its true loop 
        place_pieces(screen, pieces) #call the display the pieces
        

        for event in pygame.event.get(): #get events for the game 
            if event.type == pygame.QUIT: #if the window is closed
                running = False #stop the program 
            
            clicked_pieces(event, pieces)

        pygame.display.flip()  #Updates the window since the last frame that was added via blit

    pygame.quit() #end the entire program 