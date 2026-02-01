import turtle


class Scene:
    def __init__(self, t_objet):
        self.t = t_objet
        self.t.speed(0)  # Pour dessiner instantanément
        self.gris_route = "#333333"  # N'oublie pas le '#' pour les couleurs Hexa
        self.blanc = "#FFFFFF"

    # On ajoute x, y et couleur pour rendre la fonction réutilisable
    def dessiner_rectangle(self, x, y, longueur, largeur, couleur):
        self.t.penup()
        self.t.goto(x, y)
        self.t.setheading(0)
        self.t.pendown()

        self.t.color(couleur)
        self.t.begin_fill()
        for _ in range(2):
            self.t.forward(longueur)
            self.t.left(90)
            self.t.forward(largeur)
            self.t.left(90)
        self.t.end_fill()

    def dessiner_passage_pietons(self, x, y, horizontal=True):
        for i in range(6): # On dessine 6 bandes
            if horizontal:
                # Les bandes sont verticales sur une route horizontale
                self.dessiner_rectangle(x + (i * 40), y, 20, 100, "white")
            else:
                # Les bandes sont horizontales sur une route verticale
                # On inverse longueur (100) et largeur (20)
                self.dessiner_rectangle(x, y + (i * 40), 100, 20, "white")
    def dessiner_pontilles(self, x, y, horizontal=True):
        for i in range(20):
            if horizontal:
                self.dessiner_rectangle(x + (i * 40), y, 20,2, "white")
            else:
                self.dessiner_rectangle(x, y + (i * 40), 2, 20, "white")

    def dessiner_feu(self, x, y, horizontal=True):
        if horizontal:
            # Boîtier noir horizontal
            self.dessiner_rectangle(x, y, 100, 40, "black")
            # Trois cercles alignés horizontalement
            self.dessiner_cercle(x + 25, y + 20, 12, "green")
            self.dessiner_cercle(x + 50, y + 20, 12, "orange")
            self.dessiner_cercle(x + 75, y + 20, 12, "red")
        else:
            # Boîtier noir vertical
            self.dessiner_rectangle(x, y, 40, 100, "black")
            # Trois cercles alignés verticalement
            self.dessiner_cercle(x + 20, y + 80, 12, "red")
            self.dessiner_cercle(x + 20, y + 50, 12, "orange")
            self.dessiner_cercle(x + 20, y + 20, 12, "green")
    def dessiner_cercle(self, x, y, rayon, couleur):
        self.t.penup()
        # On descend de 'rayon' car turtle trace le cercle depuis son point bas
        self.t.goto(x, y - rayon)
        self.t.setheading(0)
        self.t.pendown()
        self.t.color(couleur)
        self.t.begin_fill()
        self.t.circle(rayon)
        self.t.end_fill()

if __name__ == "__main__":
    screen = turtle.Screen()
    screen.setup(width=1.0, height=1.0)
    screen.bgcolor("green")
    screen.tracer(0)  # Désactive l'animation du dessin pour que ce soit instantané

    ma_tortue = turtle.Turtle()
    scene = Scene(ma_tortue)

    # 1. Route Horizontale
    scene.dessiner_rectangle(-1000, -150, 2000, 300, "#333333")

    # 2. Route Verticale
    scene.dessiner_rectangle(-150, -1000, 300, 2000, "#333333")

    # 3. Passage piéton sur la route horizontale (à gauche du carrefour)
    scene.dessiner_passage_pietons(-250, -100, horizontal=False)#gauche
    # 4. Passage piéton sur la route verticale (en bas du carrefour)
    scene.dessiner_passage_pietons(-110, -250, horizontal=True)#bas
    scene.dessiner_passage_pietons(-110, 150, horizontal=True)#haut
    scene.dessiner_passage_pietons(150,-100, horizontal=False)#droite
    scene.dessiner_pontilles(-1000,0, horizontal=True)#gauche
    scene.dessiner_pontilles(0,150, horizontal=False)#haut
    scene.dessiner_pontilles(150,0, horizontal=True)#droite
    scene.dessiner_pontilles(-10,-1000, horizontal=False)#bas
    scene.dessiner_feu(-250,-170, horizontal=True)#gauche
    scene.dessiner_feu(-170, 150, horizontal=False)#haut
    scene.dessiner_feu(150, 150, horizontal=True)#droite
    scene.dessiner_feu(150, -250, horizontal=False)#bas
    ma_tortue.hideturtle()
    screen.update()  # Affiche tout d'un coup
    turtle.mainloop()