import pygame
import sys

from game_controller import GameController


def main():
    pygame.init()
    
    screen_width = 800
    screen_height = 600
    screen = pygame.display.set_mode((screen_width, screen_height))
    pygame.display.set_caption("Pong Duel")
    
    clock = pygame.time.Clock()
    
    game_controller = GameController(screen_width, screen_height)
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r and game_controller.game_over:
                    game_controller.reset_game()
                elif event.key == pygame.K_q and game_controller.game_over:
                    running = False
        
        game_controller.update()
        game_controller.draw(screen)
        
        pygame.display.flip()
        clock.tick(60)
    
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
