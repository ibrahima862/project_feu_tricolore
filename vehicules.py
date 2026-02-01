import random
import uuid

class Voiture:
    def __init__(self, x, y, direction, couleur, intention=None):
        self.id = str(uuid.uuid4())[:8]
        self.x, self.y = x, y
        self.direction = direction
        self.couleur = couleur
        self.vitesse_actuelle = 0
        self.facteur_vitesse = random.uniform(0.9, 1.2)
        self.intention = intention or random.choice(["tout_droit", "gauche", "droite"])
        self.a_tourne = False
        self.reservation_carrefour = False

        # Dimensions pour le rendu et les collisions
        self.longueur = 50
        self.largeur = 26

    def dans_carrefour(self):
        return -160 < self.x < 160 and -160 < self.y < 160

    def detecter_collision(self, voitures, distance_min=85):
        for autre in voitures:
            if autre.id == self.id: continue
            dx, dy = autre.x - self.x, autre.y - self.y
            meme_voie = False
            devant = False
            dist = 0

            if self.direction == "droite":
                meme_voie, devant, dist = abs(dy) < 40, dx > 0, dx
            elif self.direction == "gauche":
                meme_voie, devant, dist = abs(dy) < 40, dx < 0, abs(dx)
            elif self.direction == "haut":
                meme_voie, devant, dist = abs(dx) < 40, dy > 0, dy
            elif self.direction == "bas":
                meme_voie, devant, dist = abs(dx) < 40, dy < 0, abs(dy)

            if meme_voie and devant and dist < distance_min:
                return True
        return False

    def peut_s_engager(self, toutes_les_voitures):
        if self.reservation_carrefour: return True
        for autre in toutes_les_voitures:
            if autre.id == self.id: continue
            if autre.dans_carrefour():
                if (self.direction in ["haut", "bas"] and autre.direction in ["gauche", "droite"]) or \
                        (self.direction in ["gauche", "droite"] and autre.direction in ["haut", "bas"]):
                    return False
        self.reservation_carrefour = True
        return True

    def tourner_si_necessaire(self):
        if self.a_tourne or not self.reservation_carrefour: return
        # On déclenche le virage selon l'axe (centre du carrefour environ à 60-120px)
        s = 100
        if self.intention == "gauche":
            if self.direction == "droite" and self.x >= s:
                self.direction, self.a_tourne = "haut", True
            elif self.direction == "gauche" and self.x <= -s:
                self.direction, self.a_tourne = "bas", True
            elif self.direction == "haut" and self.y >= s:
                self.direction, self.a_tourne = "gauche", True
            elif self.direction == "bas" and self.y <= -s:
                self.direction, self.a_tourne = "droite", True
        elif self.intention == "droite":
            if self.direction == "droite" and self.x >= -s:
                self.direction, self.a_tourne = "bas", True
            elif self.direction == "gauche" and self.x <= s:
                self.direction, self.a_tourne = "haut", True
            elif self.direction == "haut" and self.y >= -s:
                self.direction, self.a_tourne = "droite", True
            elif self.direction == "bas" and self.y <= s:
                self.direction, self.a_tourne = "gauche", True

    def avancer_avec_feu(self, feu, v_globale, scenario, toutes_les_voitures):
        dist_f = self.calculer_dist_feu()
        stop_au_feu = (scenario != "NUIT" and feu.etat in ["ROUGE", "ORANGE"] and 20 < dist_f < 110)

        if not stop_au_feu and not self.dans_carrefour() and dist_f < 60:
            if not self.peut_s_engager(toutes_les_voitures): stop_au_feu = True

        if stop_au_feu or self.detecter_collision(toutes_les_voitures):
            self.vitesse_actuelle = max(0, self.vitesse_actuelle - 6.5)
        else:
            self.vitesse_actuelle = min(v_globale * self.facteur_vitesse, self.vitesse_actuelle + 1.0)

        if self.dans_carrefour(): self.tourner_si_necessaire()
        self.appliquer_mouvement()
        if not self.dans_carrefour(): self.reservation_carrefour = False

    def appliquer_mouvement(self):
        m = {"droite": (1, 0), "gauche": (-1, 0), "haut": (0, 1), "bas": (0, -1)}
        dx, dy = m[self.direction]
        self.x += dx * self.vitesse_actuelle
        self.y += dy * self.vitesse_actuelle

    def calculer_dist_feu(self):
        if self.direction == "droite": return -260 - self.x
        if self.direction == "gauche": return self.x - 260
        if self.direction == "haut": return -260 - self.y
        if self.direction == "bas": return self.y - 260
        return 1000

    def dessiner(self, t):
        """Retour au design original avec roues, phares et feux stop"""
        t.penup()
        t.goto(self.x, self.y)
        angles = {"droite": 0, "haut": 90, "gauche": 180, "bas": 270}
        angle = angles.get(self.direction, 0)
        t.setheading(angle)

        L, l = self.longueur, self.largeur

        # 1. ROUES
        t.color("black")
        coords_roues = [(15, 13), (15, -13), (-15, 13), (-15, -13)]
        for dx, dy in coords_roues:
            t.penup()
            t.goto(self.x, self.y)
            t.setheading(angle)
            t.forward(dx)
            t.left(90)
            t.forward(dy)
            t.pendown()
            t.begin_fill()
            for _ in range(2):
                t.forward(4 if dy > 0 else -4)
                t.right(90)
                t.forward(10)
                t.right(90)
            t.end_fill()

        # 2. CARROSSERIE
        t.penup()
        t.goto(self.x, self.y)
        t.setheading(angle)
        t.backward(L / 2)
        t.left(90)
        t.backward(l / 2)
        t.pendown()
        t.color("black", self.couleur)
        t.begin_fill()
        for _ in range(2):
            t.forward(l)
            t.right(90)
            t.forward(L)
            t.right(90)
        t.end_fill()

        # 3. TOIT / VITRES
        t.penup()
        t.goto(self.x, self.y)
        t.setheading(angle)
        t.backward(5)
        t.left(90)
        t.backward(l / 2 - 3)
        t.pendown()
        t.color("black", "#333333")
        t.begin_fill()
        for _ in range(2):
            t.forward(l - 6)
            t.right(90)
            t.forward(20)
            t.right(90)
        t.end_fill()

        # 4. PHARES AVANT
        t.penup()
        t.goto(self.x, self.y)
        t.setheading(angle)
        t.forward(L / 2 - 2)
        t.left(90)
        t.forward(l / 2 - 6)
        t.dot(6, "yellow")  # Phare 1
        t.backward(l - 12)
        t.dot(6, "yellow")  # Phare 2

        # 5. FEUX ARRIÈRE (Dynamiques !)
        t.penup()
        t.goto(self.x, self.y)
        t.setheading(angle)
        t.backward(L / 2)
        # S'allument en rouge vif si la voiture freine ou est à l'arrêt
        couleur_frein = "red" if self.vitesse_actuelle < 2 else "#8B0000"
        t.left(90)
        t.forward(l / 2 - 5)
        t.dot(5, couleur_frein)
        t.backward(l - 10)
        t.dot(5, couleur_frein)
        t.penup()