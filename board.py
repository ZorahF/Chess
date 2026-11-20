import pygame


def draw_board(screen): 
    board_length = 8 #define the board max needs to be 8 x 8 

    Color1 = (154,130,108) #Define the colors: black
    Color2 = (255,255,255) #Define the colors: white 

    Screen_Width = 800 #layout for the screen width
    Screen_Height = 800 #layout for the screen height easy to divide by 8 

    screen = pygame.display.set_mode((Screen_Width, Screen_Height)) #set the screen

    #Define the individual square measurements 
    Square_Width = Screen_Width // board_length #set the width for the square
    Square_Height = Screen_Height // board_length #set the height


    #Create a 8 x 8 chess board
    for i in range(board_length):  #Row
        for j in range(board_length): #Column 
            #change color based on row and column 
            if (i + j) % 2 == 0: 
                #make the color black
                color = Color1            
            else: 
                color = Color2
            #Calculate the position 
            x = j * Square_Width #moves right
            y = i * Square_Height #moves down

            pygame.draw.rect(screen, color, pygame.Rect(x,y, Square_Width, Square_Height))

    pygame.display.flip() #display completed updates the entire window
    return screen

