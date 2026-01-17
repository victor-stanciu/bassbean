import sys, pygame

class BassBean:
    def __init__(self):
        pygame.init()
        self.clock = pygame.time.Clock()

        self.screen = pygame.display.set_mode((1200, 800))
        pygame.display.set_caption("Bass Bean")
        self.bg_color = (30, 30, 40)

    def run_game(self):
        """Start the main loop of the game"""
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()
            self.screen.fill(self.bg_color)

            pygame.display.flip()
            self.clock.tick(60)

if __name__ == '__main__':
    bb = BassBean()
    bb.run_game()

