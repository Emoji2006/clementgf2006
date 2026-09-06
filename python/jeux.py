# On importe le module pygame
import pygame

# On initialise pygame
pygame.init()

# On créé un écran pour notre programme (= une fenêtre)
ecran = pygame.display.set_mode( (800, 600) )

# On trace un cercle à l'écran
# circle(surface, couleur, centre, rayon)
pygame.draw.circle( ecran, (255, 0, 0), (100, 100), 50 )
# On met à jour l'affichage
pygame.display.update()

# A changer plus tard, met le script en pause
input("Appuyez sur Entrée pour continuer...")