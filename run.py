import pygame
from pygame.locals import *
from constants import *
from pacman import Pacman
from nodes import NodeGroup
from pellets import PelletGroup
from score import load_high_score, save_high_score


class GameController(object):
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode(SCREENSIZE, 0, 32)
        self.background = None
        self.clock = pygame.time.Clock()

        self.score = 0
        self.high_score = load_high_score()
        self.font = pygame.font.Font(None, 28)

        
    def setBackground(self):
        self.background = pygame.surface.Surface(SCREENSIZE).convert()
        self.background.fill(BLACK)

        
    def startGame(self):
        self.setBackground()
        self.nodes = NodeGroup("maze1.txt")
        self.nodes.setPortalPair((0,17), (27,17))
        self.pacman = Pacman(self.nodes.getStartTempNode())
        self.pellets = PelletGroup("maze1.txt")

    
    def update(self):
        dt = self.clock.tick(30) / 1000.0
        self.pacman.update(dt)
        self.pellets.update(dt) 
        self.checkPelletEvents()
        self.checkEvents()
        self.render()

        
    def checkEvents(self):
        for event in pygame.event.get():
            if event.type == QUIT:
                exit()

                
    def render(self):
        self.screen.blit(self.background, (0, 0))
        self.nodes.render(self.screen)
        self.pellets.render(self.screen)
        self.pacman.render(self.screen)

        score_text = self.font.render(f"Score: {self.score}", True, (255, 255, 255))
        best_text = self.font.render(f"Best: {self.high_score}", True, (255, 255, 0))

        self.screen.blit(score_text, (10, 10))
        self.screen.blit(best_text, (10, 40))

        pygame.display.update()


    def checkPelletEvents(self):
        pellet = self.pacman.eatPellets(self.pellets.pelletList)
        if pellet:
            self.pellets.numEaten += 1
            self.pellets.pelletList.remove(pellet)


    def addScore(self, points):
        self.score += points

        if self.score > self.high_score:
            self.high_score = self.score
            save_high_score(self.high_score)


    def checkPelletEvents(self):
        pellet = self.pacman.eatPellets(self.pellets.pelletList)
        if pellet:
            self.pellets.numEaten += 1
            self.pellets.pelletList.remove(pellet)
            self.addScore(10)

        
if __name__ == "__main__":
    game = GameController()
    game.startGame()
    while True:
        game.update()