import pyxel
# fenetre de 128 * 128 pixels
pyxel.init(254, 128, title="Mon premier jeu")
pyxel.load("res.pyxres")

fin_de_partie = False

#Variables de l'environnement
fenetre_x = 254
fenetre_y = 128
sol = 112

#position initiale du personnage (coin haut gauche du carré)
taille_perso_x = 7
taille_perso_y = 14
perso_x = 60
perso_y = sol - taille_perso_y
vitesse = 2

#Variables de l'obstacle
taille_obstacle_x = 9
taille_obstacle_y = 14
obstacle_x = 100
obstacle_y = sol - taille_obstacle_y

#Variables du saut
saut_actif = False
vitesse_saut = 0
gravité = 1
hauteur_saut = -8


def deplacer_perso(x, y):
    """Renvoie la nouvelle position du personnage selon les touches appuyées"""
    
    global saut_actif, vitesse_saut
    
    #Déplacements horizontaux
    if pyxel.btn(pyxel.KEY_RIGHT) and x < fenetre_x - taille_perso_x:
        x += vitesse
    if pyxel.btn(pyxel.KEY_LEFT) and x > 0:
        x -= vitesse
    #if pyxel.btn(pyxel.KEY_DOWN) and y < 128 - 10:
     #   y += vitesse
    #if pyxel.btn(pyxel.KEY_UP) and y > 0:
     #   y -= vitesse
    
    #Sauts
    if pyxel.btn(pyxel.KEY_SPACE) and not saut_actif:
        vitesse_saut = hauteur_saut
        saut_actif = True
        
    if saut_actif:
        
        #Appliquer un effet de gravité
        vitesse_saut += gravité
        y += vitesse_saut
        
        #Vérifier si le personnage touche le sol
        if y >= sol - taille_perso_y:
            y = sol - taille_perso_y
            vitesse_saut = 0
            saut_actif = False
        
            
            
    return x, y
    

def collision(x1, y1, l1, h1, x2, y2, l2, h2):
    """Renvoie True si les deux éléments se chevauchent"""
    return x1 < x2 + l2 and x2 < x1 + l1 and y1 < y2 + h2 and y2 < y1 + h1


def update():
    """Mise à jour des variables (30 fois par seconde)"""
    global perso_x, perso_y, fin_de_partie
    
    #Déplacements du personnage
    perso_x, perso_y = deplacer_perso(perso_x, perso_y)
    
    #Détection des collisions entre personnage et obstacle
    if collision(perso_x, perso_y, taille_perso_x, taille_perso_y, obstacle_x, obstacle_y, taille_obstacle_x, taille_obstacle_y):
        fin_de_partie = True
    
    #print(fin_de_partie)
    


def draw():
    """Dessin de l'image (30 fois / sec)"""
    pyxel.cls(6)                                    # efface l'ecran en noir
    pyxel.blt(obstacle_x, obstacle_y, 2, 76, 9, taille_obstacle_x, taille_obstacle_y, 6)  #sapin de noel
    #pyxel.blt(perso_x, perso_y, 0, 29, 51, taille_perso_x, taille_perso_y, 0)    # sprite du personnage (x, y, img, u, v, l, h, 0) 19 33
    pyxel.blt(perso_x, perso_y, 2, 28, 27, taille_perso_x, taille_perso_y, 6)    # sprite du personnage version petit(x, y, img, u, v, l, h, 0) 
    pyxel.blt(0, sol, 1, 0, 0, 255, 16, 0)          #Dessine le sol
    #pyxel.rect(obstacle_x, obstacle_y, taille_obstacle_x, taille_obstacle_y, 3)


pyxel.run(update, draw)   