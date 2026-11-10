import pygame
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
    Pawn("black", 2, 0),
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


if __name__ == "__main__": #want to just excute the file within the block
    screen = pygame.display.set_mode((800, 800)) #Set the display outside draw in order to call screen 

    draw_board(screen) #call to draw the board 
    running = True #set running to be true
    while running: #while its true loop 
        for event in pygame.event.get(): #get events for the game 
            if event.type == pygame.QUIT: #if the window is closed
                running = False #stop the program 
        screen.blit(white_pawn.image, (0,600)) #Display the image ontop of the screen image
        screen.blit(white_pawn1.image, (100,600)) 
        pygame.display.flip()  #Updates the window since the last frame that was added via blit

    pygame.quit() #end the entire program 