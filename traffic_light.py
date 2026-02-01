import turtle


class FeuTricolore:
    def __init__(self, x, y, orientation):
        self.x = x
        self.y = y
        self.orientation = orientation  # "horizontal" ou "vertical"
        self.etat = "ROUGE"

    def dessiner(self, t):
        t.hideturtle()
        t.penup()
        t.goto(self.x, self.y)

        # Dimensions du boîtier
        longueur = 60
        largeur = 22

        # 1. DESSIN DU BOÎTIER (Noir)
        t.setheading(0 if self.orientation == "vertical" else 90)
        t.color("black", "#222222")
        t.begin_fill()
        for _ in range(2):
            t.forward(largeur)
            t.right(90)
            t.forward(longueur)
            t.right(90)
        t.end_fill()

        # 2. DESSIN DES 3 LENTILLES
        # Positions relatives des centres des cercles
        positions = [10, 30, 50]  # Haut, Milieu, Bas (ou Gauche, Milieu, Droite)
        couleurs_normales = ["red", "orange", "#00FF00"]  # Rouge, Orange, Vert vif
        etats_possibles = ["ROUGE", "ORANGE", "VERT"]

        for i in range(3):
            # Calcul de la position de chaque lentille
            t.penup()
            if self.orientation == "vertical":
                t.goto(self.x + largeur / 2, self.y - positions[i])
            else:
                t.goto(self.x + positions[i], self.y + largeur / 2)

            # Si l'état actuel correspond à la lentille, on l'allume, sinon gris foncé
            if self.etat == etats_possibles[i]:
                couleur_finale = couleurs_normales[i]
            else:
                couleur_finale = "#444444"  # Lentille éteinte

            t.dot(14, couleur_finale)

            # Petit effet de reflet sur la lentille allumée
            if self.etat == etats_possibles[i]:
                t.forward(2)
                t.left(90)
                t.forward(2)
                t.dot(4, "white")