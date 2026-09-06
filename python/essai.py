# On importe le module pygame
import pygame

# On initialise pygame
pygame.init()

# On créé une horloge (pour les FPS)
horloge = pygame.time.Clock()

# On créé un écran pour notre programme (= une fenêtre)
ecran = pygame.display.set_mode( (800, 600) )

# On trace un cercle à l'écran
# circle(surface, couleur, centre, rayon)
pygame.draw.circle( ecran, (255, 0, 0), (100, 100), 50 )

# On créé une variable pour sortir de la boucle principale
marche = True

# On met en place la boucle principale d'affichage
while marche:
    # On récupère la liste des évènements actuels
    evenements = pygame.event.get()

    # On fait le tour de la liste des évènements
    for evenement in evenements:
        # Si l'évènement actuel est de type QUIT
        if evenement.type == pygame.QUIT:
            # On sort de la boucle
            marche = False

        # Si on a appuyé sur une touche du clavier
        elif evenement.type == pygame.KEYDOWN:
            # Si on a appuyé sur la touche Echap (Esc)
            if evenement.key == pygame.K_ESCAPE:
                # On sort de la boucle
                marche = False
           

    # On met à jour l'affichage
    pygame.display.update()

    # On demande à l'horloge de caler la fréquence d'affichage
    # sur un certain nombre d'images par seconde
    horloge.tick(30)