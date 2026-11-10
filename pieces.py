import pygame
class Pieces: 

    def __init__(self, type, color, row, column): 
        self.type = type
        self.color = color 
        self.row = row 
        self.column = column 
        self.is_active = True

    def is_active(self): 
        return self.is_active
    
    #When it gets removed or added back on, maybe a method when its get removed set inactive
    def is_active(self, value): 
        self.is_active = value 

class Pawn(Pieces): #Made a child piece which is pawn
    #get image based on color
    def __init__(self,color,row,column): #making another initialized for the object 
        super().__init__("Pawn", color, row, column) #calls the parent constructor  
        self.img = self.color + self.type.lower() + ".png"  #image file 
        self.image = self.get_image() #calls get image 
        

    def get_image(self): 
        self.image = pygame.image.load(self.img) #loads the image given the path from self.image
        return self.image  #return to display

class Knight(Pieces): #Made a child piece which is pawn
    #get image based on color
    def __init__(self,color,row,column): #making another initialized for the object 
        super().__init__("Knight", color, row, column) #calls the parent constructor  
        self.img = self.color + self.type.lower() + ".png"  #image file 
        self.image = self.get_image() #calls get image 
        

    def get_image(self): 
        self.image = pygame.image.load(self.img) #loads the image given the path from self.image
        return self.image  #return to display

class Bishop(Pieces): #Made a child piece which is pawn
    #get image based on color
    def __init__(self,color,row,column): #making another initialized for the object 
        super().__init__("Bishop", color, row, column) #calls the parent constructor  
        self.img = self.color + self.type.lower() + ".png"  #image file 
        self.image = self.get_image() #calls get image 
        

    def get_image(self): 
        self.image = pygame.image.load(self.img) #loads the image given the path from self.image
        return self.image  #return to display
    
class King(Pieces): #Made a child piece which is pawn
    #get image based on color
    def __init__(self,color,row,column): #making another initialized for the object 
        super().__init__("King", color, row, column) #calls the parent constructor  
        self.img = self.color + self.type.lower() + ".png"  #image file 
        self.image = self.get_image() #calls get image 
        

    def get_image(self): 
        self.image = pygame.image.load(self.img) #loads the image given the path from self.image
        return self.image  #return to display
    
class Queen(Pieces): #Made a child piece which is pawn
    #get image based on color
    def __init__(self,color,row,column): #making another initialized for the object 
        super().__init__("Queen", color, row, column) #calls the parent constructor  
        self.img = self.color + self.type.lower() + ".png"  #image file 
        self.image = self.get_image() #calls get image 
        

    def get_image(self): 
        self.image = pygame.image.load(self.img) #loads the image given the path from self.image
        return self.image  #return to display
    
class Rook(Pieces): #Made a child piece which is pawn
    #get image based on color
    def __init__(self,color,row,column): #making another initialized for the object 
        super().__init__("Rook", color, row, column) #calls the parent constructor  
        self.img = self.color + self.type.lower() + ".png"  #image file 
        self.image = self.get_image() #calls get image 
        

    def get_image(self): 
        self.image = pygame.image.load(self.img) #loads the image given the path from self.image
        return self.image  #return to display