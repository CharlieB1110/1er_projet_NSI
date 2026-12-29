import pyxel
import random
# fenetre de 128 * 128 pixels
pyxel.init(254, 128, title="Mon premier jeu")
pyxel.load("res2.pyxres")

fin_de_partie = False

#Variables de l'environnement
fenetre_x = 254
fenetre_y = 128
#sol = 112
nb_cadeaux = 0

#position initiale du personnage (coin haut gauche du carré)
taille_perso_x = 7
taille_perso_y = 14
perso_x = 60
perso_y = 60 - taille_perso_y
vitesse = 2

#Liste des obstacles (x, y, taille_x, taille_y)
obstacles = [
    (100, 98, 9, 14),
    (80, 98, 9, 14)
]

#Liste des cadeaux (x, y, taille_x, taille_y)
cadeaux = [
    (140, 103, 8, 9),
    (10, 51, 8, 9)
]

#Liste des plateformes (x, y, taille_x, taille_y)
plateformes = [
    (0, 112, 154, 16),     # sol
    (0, 60, 100, 10),
    (160, 102, 50, 10),
    (135, 80, 20, 10),
    (110, 70, 15, 10)
]

#Variables du saut
saut_actif = True
gravité = 1
hauteur_saut = -8
vitesse_chute = 0


def collision(x1, y1, l1, h1, x2, y2, l2, h2):
    """Renvoie True si les deux éléments se chevauchent"""
    return x1 < x2 + l2 and x2 < x1 + l1 and y1 < y2 + h2 and y2 < y1 + h1



def collision_plateforme(x, y, ancien_y, plateforme):
    """Renvoie True si le personnage atterit sur une plateforme"""
    
    px, py, pl, ph = plateforme
    
    bas_perso = y + taille_perso_y
    ancien_bas = ancien_y + taille_perso_y
    
    #Chevauchement horizontal
    horizontal = x < px + pl and px < x + taille_perso_x
    
    #Le personnage traverse le haut de la plateforme en tombant et pas en montant
    vertical = ancien_bas <= py and bas_perso >= py
    
    return horizontal and vertical and vitesse_chute >= 0
    

def deplacer_perso(x, y):
    """Renvoie la nouvelle position du personnage selon les touches appuyées"""
    
    global saut_actif, vitesse_chute
    
    #Mémoriser l'ancienne position
    ancien_x = x
    ancien_y = y
        
    #Déplacements horizontaux
    if pyxel.btn(pyxel.KEY_RIGHT) and x < fenetre_x - taille_perso_x:
        x += vitesse
    if pyxel.btn(pyxel.KEY_LEFT) and x > 0:
        x -= vitesse
        
    #Vérifier collisions horizontales avec plateformes
    for plateforme in plateformes :
        
        px, py, pl, ph = plateforme
        
        if collision(x, y, taille_perso_x, taille_perso_y, px, py, pl, ph):
            
            #Collision par la gauche
            if ancien_x + taille_perso_x <= px :
                x = px - taille_perso_x
            
            #Collision par la droite
            elif ancien_x >= px + pl :
                x = px + pl
    
    #Sauts
    if pyxel.btn(pyxel.KEY_SPACE) and not saut_actif:
        vitesse_chute = hauteur_saut
        saut_actif = True
        
    #Gravité
    vitesse_chute += gravité
    y += vitesse_chute
    saut_actif = True
    
    #Vérifier collisions verticales avec plateformes 
    for plateforme in plateformes :
        
        px, py, pl, ph = plateforme
        
        if collision(x, y, taille_perso_x, taille_perso_y, px, py, pl, ph):
            
            #Collision par le dessus
            if ancien_y + taille_perso_y <= py and vitesse_chute >= 0 :
                y = py - taille_perso_y
                vitesse_chute = 0
                saut_actif = False
            
            #Collision par le dessous
            elif ancien_y >= py + ph and vitesse_chute < 0 :
                y = py + ph
                vitesse_chute = 0
            


    return x, y
    


#-----------------------------------------------------------------------------------------------------------------------

def update():
    """Mise à jour des variables (30 fois par seconde)"""
    global perso_x, perso_y, fin_de_partie, nb_cadeaux, cadeau_x, cadeau_y
    
    fin_de_partie = False
    
    #Déplacements du personnage
    perso_x, perso_y = deplacer_perso(perso_x, perso_y)
    
    #Détection des collisions entre personnage et obstacle
    for obstacle in obstacles :
        
        ox, oy, ol, oh = obstacle
        
        if collision(perso_x, perso_y, taille_perso_x, taille_perso_y, ox, oy, ol, oh):
            fin_de_partie = True

    #Détection des collisions entre personnage et cadeau
    for i in range(len(cadeaux)):
        
        cx, cy, cl, ch = cadeaux[i]
        
        if collision(perso_x, perso_y, taille_perso_x, taille_perso_y, cx, cy, cl, ch):
            
            nb_cadeaux += 1
            cadeaux[i] = (-100, -100, cl, ch)
        
    
    #print(fin_de_partie)
    


def draw():
    """Dessin de l'image (30 fois / sec)"""
    pyxel.cls(6)                                    # efface l'ecran en noir

    #Dessin des plateformes 
    for plateforme in plateformes :
        
        px, py, pl, ph = plateforme
        
        pyxel.rect(px, py, pl, ph, 7)
        
    #Dessin des obstacles
    for obstacle in obstacles :
        
        ox, oy, ol, oh = obstacle
        
        pyxel.blt(ox, oy, 2, 76, 9, ol, oh, 6)
    
    #Dessin des cadeaux
    for cadeau in cadeaux :
        
        cx, cy, cl, ch = cadeau
        
        pyxel.blt(cx, cy, 2, 20, 107, cl, ch, 6)
    
    
    
    pyxel.blt(perso_x, perso_y, 2, 28, 27, taille_perso_x, taille_perso_y, 6)    # sprite du personnage (x, y, img, u, v, l, h, 0)
    
    if fin_de_partie:
        pyxel.text(46, 56, "GAME OVER", 8)
    pyxel.text(10, 10, "CADEAUX : " + str(nb_cadeaux) + " / 3", 8)
    


pyxel.run(update, draw)