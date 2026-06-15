import pygame

class Game():
    def __init__(self, lives: int):
        self.__lives = lives
        self.__score = 0  
        self.__level = 1 

    def render_ui(self, font: pygame.font, screen: pygame.Surface )-> None:
        lives = font.render("Lives:"+str(self.__lives), False, pygame.Color('#FFFFFF'))
        score = font.render("Score:"+str(self.__score), False, pygame.Color('#FFFFFF'))
        level = font.render("Level:"+str(self.__level), False, pygame.Color('#FFFFFF'))
        screen.blit(lives,(20,10))
        screen.blit(score,(20,60))
        screen.blit(level,(20,110))
    
    def update_lives(self, lives: int)-> None:
        self.__lives = lives

    def update_score(self, score: int)-> None:
        self.__score += score

    def update_level(self, level: int)-> None:
        self.__level = level

    def get_score(self)-> int:
        return self.__score

    def get_level(self)-> int:
        return self.__level
