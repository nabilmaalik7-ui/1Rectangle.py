import pygame
pygame.init()
screen = pygame.display.set_mode((800,800))
screen.fill("orange")

class Rectangle():
    def __init__(self, color, x, y, width, height):
        self.color = color
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.screen = screen
    def draw(self):
        pygame.draw.rect(self.screen, self.color, (self.x, self.y, self.width, self.height))
    def rect(self):
        self.width += self.height
        self.height += self.width
        pygame.draw.rect(self.screen, self.color, (self.x, self.y, self.width, self.height))

shape = Rectangle("blue", 100,100, 5, 3)






while True:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            pygame.quit()
        if i.type == pygame.MOUSEBUTTONDOWN:
           shape.draw()
           pygame.display.update()
        elif i.type == pygame.MOUSEBUTTONUP:
            shape.rect()
            pygame.display.update()
        elif i.type == pygame.MOUSEMOTION:
            tos = pygame.mouse.get_pos()
            customized_shape =  Rectangle("blue", 100,100, 5, 3)
            customized_shape.draw()
            pygame.display.update()



















