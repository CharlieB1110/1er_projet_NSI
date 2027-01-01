import pyxel
import random
# fenetre de 128 * 128 pixels
pyxel.init(254, 128, title="Mon premier jeu")
pyxel.load("res2.pyxres")

perdu : bool = False
gagné : bool = False

fenetre_x : int = 254
fenetre_y : int = 128

nb_cadeaux : int = 0

#position initiale du personnage (coin haut gauche du carré)
taille_perso_x : int = 7
taille_perso_y : int = 14

perso_x : int = 0
perso_y : int = 0

vitesse : int = 2

#Variables de la gravité
saut_actif  : bool = True
gravité : int = 1
hauteur_saut : int = -9
vitesse_chute : int = 0

niveaux : list[dict] = [
    
    #Niveau 1 -------------------------------
    {
        "obstacles" : [
            (110, 98, 9, 14),
            (400, 98, 9, 14)
        ],
        
        "cadeaux" : [
            (90, 103, 8, 9),
            (250, 61, 8, 9),
            (450, 103, 8, 9)
        ],
        
        "plateformes" : [
            (-100, -1000, 100, 2000),
            (0, 112, 154, 16),
            (170, 90, 20, 10),
            (210, 70, 60, 10),
            (300, 90, 30, 22),
            (300, 112, 250, 16),
            (550, -1000, 100, 2000)
        ],
        
        "maison" : (2, 72, 40, 40)
        
    },
    
    #Niveau 2 --------------------------------
    
    {
        "obstacles" : [
            (215, 46, 9, 14),
            (325, 98, 9, 14),
            (334, 98, 9, 14)
        ],
        
        "cadeaux" : [
            (290, 21, 8, 9),
            (430, 103, 8, 9),
            (685, 31, 8, 9)
        ],
        
        "plateformes" : [
            (-100, -1000, 100, 2000),
            (0, 112, 154, 16),
            (170, 80, 20, 10),
            (190, 70, 20, 10),
            (210, 60, 20, 10),
            (230, 50, 20, 10),
            (250, 40, 20, 10),
            (270, 30, 40, 10),
            (310, 112, 90, 16),
            (430, 112, 100, 16),
            (530, 102, 20, 10),
            (560, 80, 20, 10),
            (590, 60, 20, 10),
            (610, 112, 100, 16),
            (620, 40, 80, 10),
            (700, -1000, 100, 2000)
        ],
        
        "maison" : (658, 72, 40, 40)
        
    },
    
    #Niveau 3 -------------------------------
    
    {
    
        "obstacles" : [
            (150, 98, 9, 14),
            (159, 98, 9, 14),
            (168, 98, 9, 14),
            (177, 98, 9, 14),
            (186, 98, 9, 14),
            
            (505, 76, 9, 14),
            (514, 76, 9, 14),
            (523, 76, 9, 14),
            (532, 76, 9, 14),
            (541, 76, 9, 14),
            
            (870, 76, 9, 14)
        ],
        
        "cadeaux" : [
            (210, 51, 8, 9),
            (420, 55, 8, 9),
            (712, 116, 8, 9)
        ],
        
        "plateformes" : [
            (-100, -1000, 100, 2000),
            (0, 112, 300, 16),
            (145, 92, 55, 5),
            (200, 60, 30, 10),
            (320, 84, 10, 100),
            (340, 84, 10, 100),
            (360, 84, 10, 100),
            (400, 64, 30, 8),
            (430, 22, 8, 50),
            (380, 112, 300, 16),
            (500, 90, 55, 5),
            (720, 90, 300, 38),
            (710, 125, 10, 10),
            (1020, -1000, 100, 2000)
        ],
        
        "maison" : (2, 72, 40, 40)
    
    }
    
]

niveau_actuel : int = 0

def charger_niveau(numero : int) -> None:
    """Entre les variables du niveau demandé dans les listes"""
    global obstacles, cadeaux, plateformes, maison, nb_cadeaux
    global perso_x, perso_y
    global vitesse_chute, saut_actif
    
    obstacles = niveaux[numero - 1]["obstacles"].copy()
    cadeaux = niveaux[numero - 1]["cadeaux"].copy()
    plateformes = niveaux[numero - 1]["plateformes"].copy()
    maison = niveaux[numero - 1]["maison"]
    
    nb_cadeaux = 0
    
    perso_x = 60
    perso_y = 112 - taille_perso_y
    
    vitesse_chute = 0
    saut_actif = False


def collision(x1: int , y1: int , l1: int , h1: int , x2: int , y2: int , l2: int , h2: int )-> bool:
    """Renvoie True si les deux éléments se chevauchent"""
    return x1 < x2 + l2 and x2 < x1 + l1 and y1 < y2 + h2 and y2 < y1 + h1



def collision_plateforme(x: int , y: int , ancien_y: int , plateforme : tuple) -> bool:
    """Renvoie True si le personnage atterit sur une plateforme"""
    
    px, py, pl, ph = plateforme
    
    bas_perso = y + taille_perso_y
    ancien_bas = ancien_y + taille_perso_y
    
    #Chevauchement horizontal
    horizontal = x < px + pl and px < x + taille_perso_x
    
    #Le personnage traverse le haut de la plateforme en tombant et pas en montant
    vertical = ancien_bas <= py and bas_perso >= py
    
    return horizontal and vertical and vitesse_chute >= 0


def deplacer_decor(décalage: int ) -> None:
    """Déplace tous les éléments de décor"""
    
    global maison
    
    #Déplacer les plateformes
    for i in range(len(plateformes)) :
        
        px, py, pl, ph = plateformes[i]
        
        plateformes[i] = (px + décalage, py, pl, ph)
    
    #Déplacer les obstacles
    for i in range(len(obstacles)) :
        
        ox, oy, ol, oh = obstacles[i]
        
        obstacles[i] = (ox + décalage, oy, ol, oh)
        
    #Déplacer les cadeaux
    for i in range(len(cadeaux)) :
        
        cx, cy, cl, ch = cadeaux[i]
        
        cadeaux[i] = (cx + décalage, cy, cl, ch)
        
    #Déplacer la maison
    mx, my, ml, mh = maison
    
    maison = (mx + décalage, my, ml, mh)
    

def deplacer_perso(x: int , y: int ) -> int:
    """Renvoie la nouvelle position du personnage selon les touches appuyées"""
    
    global saut_actif, vitesse_chute, gagné, perdu, nb_cadeaux
    
    
    
    #Mémoriser l'ancienne position
    ancien_x : int = x
    ancien_y : int = y
        
    #Déplacements horizontaux
    if pyxel.btn(pyxel.KEY_RIGHT) and x < fenetre_x - taille_perso_x:
        x += vitesse
    if pyxel.btn(pyxel.KEY_LEFT) and x > 0:
        x -= vitesse
        
    #Défilement du décor
    décalage : int = 0
        
    #Défilement du décor quand le personnage est à droite de l'écran
    if pyxel.btn(pyxel.KEY_RIGHT) and x >= fenetre_x - 50 :
        
        x = fenetre_x - 50
        décalage = -vitesse
        
    #Défilement du décor quand le personnage est à gauche de l'écran
    if pyxel.btn(pyxel.KEY_LEFT) and x <= 50 :
        
        x = 50
        décalage = vitesse
        
    if décalage != 0 :
        deplacer_decor(décalage)
        
    #Déplacement relatif du personnage par rapport aux plateformes
    déplacement_relatif : int = (x - ancien_x) - décalage
        
    #Vérifier collisions horizontales avec plateformes
    for i in range(len(plateformes)) :
        
        px, py, pl, ph = plateformes[i]
        
        collision_verticale = y < py + ph and py < y + taille_perso_y
        
        collision_horizontale = x < px + pl and px < x + taille_perso_x
        
        if collision_verticale and collision_horizontale :
            
            if déplacement_relatif > 0 :
                x = px - taille_perso_x
                
            if déplacement_relatif < 0 :
                x = px + pl
    
    #Sauts
    if pyxel.btn(pyxel.KEY_SPACE) and not saut_actif:
        vitesse_chute = hauteur_saut
        saut_actif = True
        
    #Gravité
    vitesse_chute += gravité
    y += vitesse_chute
    saut_actif = True
    
    #Vérifier si le personnage est tombé dans le vide
    if y > fenetre_y :
        perdu = True
    
    #Vérifier collisions verticales avec plateformes 
    for i in range(len(plateformes)) :
        
        px, py, pl, ph = plateformes[i]
        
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
                
    #Détection des collisions entre personnage et obstacle
    for i in range(len(obstacles)) :
        
        ox, oy, ol, oh = obstacles[i]
        
        if collision(x, y, taille_perso_x, taille_perso_y, ox, oy, ol, oh):
            perdu = True
    
    #Détection des collisions entre personnage et cadeau
    for i in range(len(cadeaux)):
        
        cx, cy, cl, ch = cadeaux[i]
        
        if collision(x, y, taille_perso_x, taille_perso_y, cx, cy, cl, ch):
            
            nb_cadeaux += 1
            cadeaux[i] = (-1000, -1000, cl, ch)
            
    #Détection des collisions entre personnage et maison
    if nb_cadeaux == 3 :
        
        mx, my, ml, mh = maison
        
        if collision(x, y, taille_perso_x, taille_perso_y, mx, my, ml, mh) :
            
            gagné = True

            


    return x, y
    


#-----------------------------------------------------------------------------------------------------------------------

def update():
    """Mise à jour des variables (30 fois par seconde)"""
    global perso_x, perso_y, perdu, gagné, niveau_actuel
    
    if pyxel.btnp(pyxel.KEY_1) and niveau_actuel == 0:
        
        niveau_actuel = 1
        charger_niveau(niveau_actuel)
        
    if pyxel.btnp(pyxel.KEY_2) and niveau_actuel == 0:
        
        niveau_actuel = 2
        charger_niveau(niveau_actuel)
        
    if pyxel.btnp(pyxel.KEY_3) and niveau_actuel == 0:
        
        niveau_actuel = 3
        charger_niveau(niveau_actuel)
        
    if niveau_actuel > 0 :
        
        if not (perdu or gagné) :
            
            #Déplacements du personnage
            perso_x, perso_y = deplacer_perso(perso_x, perso_y)
            
        elif perdu and pyxel.btnp(pyxel.KEY_R) :
            
            #Relancer la partie
            perdu = False
            charger_niveau(niveau_actuel)
            
        elif gagné and pyxel.btnp(pyxel.KEY_A):
            
            gagné = False
            
            #Revenir à la sélection du niveau
            niveau_actuel = 0
        
        
   
    


def draw():
    """Dessin de l'image (30 fois / sec)"""
    
    if niveau_actuel == 0 :
    
        pyxel.cls(6)
    
        pyxel.rect(87, 30, 80, 20, 1)
        pyxel.rect(87, 60, 80, 20, 1)
        pyxel.rect(87, 90, 80, 20, 1)
        
        pyxel.text(93, 37, "'1' POUR NIVEAU 1", 7)
        pyxel.text(93, 67, "'2' POUR NIVEAU 2", 7)
        pyxel.text(93, 97, "'3' POUR NIVEAU 3", 7)
        
        pyxel.text(10, 12, "RECUPEREZ 3 CADEAUX PUIS ENTREZ DANS LA MAISON POUR GAGNER", 8)
    
    if niveau_actuel > 0:
        
        pyxel.cls(6)                                    # efface l'ecran en bleu clair
        
        #Dessin de la maison
        mx, my, ml, mh = maison
        
        pyxel.blt(mx, my, 2, 52, 176, ml, mh, 6)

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
        
        #conteur de cadeaux
        pyxel.text(10, 10, "CADEAUX : " + str(nb_cadeaux) + " / 3", 8)
        
        if niveau_actuel == 1 :
            
            pyxel.text(80, 10, "ESPACE : SAUTER", 1)
            pyxel.text(150, 10, "FLECHES : GAUCHE/DROITE", 1)
        
        if perdu :
            
            pyxel.rect(0, 0, fenetre_x, fenetre_y, 0)
            pyxel.text(109, 47, "GAME OVER", 8)
            pyxel.text(97, 57, "R POUR RELANCER", 7)
            
        if gagné :
            
            pyxel.rect(0, 0, fenetre_x, fenetre_y, 0)
            pyxel.text(111, 47, "VICTOIRE", 10)
            pyxel.text(75, 57, "A POUR CHOISIR LES NIVEAUX", 7)
        
        
    


pyxel.run(update, draw)