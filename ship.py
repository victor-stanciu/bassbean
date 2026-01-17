import pygame

class Ship:
    def __init__(self, bb_game):
        self.screen = bb_game.screen
        self.screen_rect = bb_game.screen.get_rect()

        self.image = pygame.image.load('images/bean.png')
        self.image = pygame.transform.scale(self.image, (100,80))


        self.rect = self.image.get_rect()

        self.rect.midbottom = self.screen_rect.midbottom

    def blitme(self):
        self.screen.blit(self.image, self.rect)
