import turtle


class Scene:
    def __init__(self, t):
        self.t = t
        self.t.hideturtle()
        self.gris_route = "#4C4C4C"
        self.gris_trottoir = "#A9A9A9"
        self.vert_bordure_sep="#7FB55A"

    def rectangle(self, x, y, w, h, c):
        self.t.penup()
        self.t.goto(x, y)
        self.t.setheading(0)
        self.t.pendown()
        self.t.color(c, c)
        self.t.begin_fill()
        for _ in range(2): self.t.forward(w); self.t.left(90); self.t.forward(h); self.t.left(90)
        self.t.end_fill()

    def dessiner_separtation_voie(self, x, y, horizontal=True):
        if horizontal:
            # Boîtier noir horizontal
            self.rectangle(x, y, 800, 100, self.vert_bordure_sep)
        else:
            # Boîtier noir vertical
            self.rectangle(x, y, 100, 600, self.vert_bordure_sep)
    def dessiner_bordure_separation(self,x,y,horizontal=True):
        if horizontal:
            self.rectangle(x, y, 800, 2, "white")
        else:
            self.rectangle(x, y, 2, 400, "white")

    def dessiner_passage_pieton(self, x, y, horizontal=True):
        """Dessine les bandes blanches (zèbres)"""
        for i in range(10):
            if horizontal:
                self.rectangle(x + (i * 40), y, 20, 100, "white")
            else:
                self.rectangle(x, y + (i * 40), 100, 20, "white")

    def coin_propre(self, x, y, angle_depart):
        self.t.penup()
        self.t.goto(x, y)
        self.t.setheading(angle_depart)
        self.t.color(self.gris_trottoir)
        self.t.begin_fill()
        self.t.forward(50)
        self.t.left(90)
        self.t.circle(50, 90)
        self.t.goto(x, y)
        self.t.end_fill()

    def tracer_pointilles(self, x1, y1, x2, y2, vertical=False):
        """Sépare les deux voies de circulation"""
        self.t.penup()
        self.t.goto(x1, y1)
        self.t.color("white")
        self.t.pensize(2)
        dist = abs(x2 - x1) if not vertical else abs(y2 - y1)
        if vertical:
            self.t.setheading(90)
        else:
            self.t.setheading(0)

        for _ in range(int(dist / 50)):
            self.t.pendown()
            self.t.forward(25)
            self.t.penup()
            self.t.forward(25)

    def dessiner_carrefour(self):
        self.t.clear()

        # 1. BITUME
        self.rectangle(-1000, -200, 2000, 400, self.gris_route)  # Route H
        self.rectangle(-200, -1000, 400, 2000, self.gris_route)  # Route V

        # 2. TROTTOIRS (Bandes et Coins)
        # Haut-Gauche
        self.rectangle(-1000, 200, 750, 50, self.gris_trottoir)
        self.rectangle(-250, 250, 50, 750, self.gris_trottoir)
        self.coin_propre(-250, 250,  -90)
        # Haut-Droite
        self.rectangle(250, 200, 750, 50, self.gris_trottoir)
        self.rectangle(200, 250, 50, 750, self.gris_trottoir)
        self.coin_propre(250, 250, -180)
        # Bas-Gauche
        self.rectangle(-1000, -250, 750, 50, self.gris_trottoir)
        self.rectangle(-250, -1000, 50, 750, self.gris_trottoir)
        self.coin_propre(-250, -250, 0)
        # Bas-Droite
        self.rectangle(250, -250, 750, 50, self.gris_trottoir)
        self.rectangle(200, -1000, 50, 750, self.gris_trottoir)
        self.coin_propre(250, -250, 90)


        # 3. PASSAGES PIÉTONS
        self.dessiner_passage_pieton(-190, 200, horizontal=True)  # Nord
        self.dessiner_passage_pieton(-190, -300, horizontal=True)  # Sud
        self.dessiner_passage_pieton(-300, -190, horizontal=False)  # Ouest
        self.dessiner_passage_pieton(200, -190, horizontal=False)  # Est
        self.dessiner_separtation_voie(200,-50,horizontal=True)#droite
        self.dessiner_separtation_voie(-1000, -50, horizontal=True)  # gauche
        self.dessiner_separtation_voie(-50, 200, horizontal=False)  # haut
        self.dessiner_separtation_voie(-50, -800, horizontal=False)  # bas
        self.dessiner_bordure_separation(-1000, 50, horizontal=True) #gauche
        self.dessiner_bordure_separation(-1000, -50, horizontal=True) #gauche
        self.dessiner_bordure_separation(200, 50, horizontal=True) #droite
        self.dessiner_bordure_separation(200, -50, horizontal=True) #droite
        self.dessiner_bordure_separation(-50, 200, horizontal=False) #haut
        self.dessiner_bordure_separation(50, 200, horizontal=False)  #haut
        self.dessiner_bordure_separation(50, -600, horizontal=False)  #bas
        self.dessiner_bordure_separation(-50, -600, horizontal=False)  #bas
        # 4. SÉPARATION DES VOIES (Pointillés axiaux)
        self.tracer_pointilles(-1000, 120, -300, 0)  # Ouest
        self.tracer_pointilles(-1000, -120, -300, 0)  # Ouest
        self.tracer_pointilles(320, 120, 1000, 0)  # Est
        self.tracer_pointilles(320, -120, 1000, 0)  # Est
        self.tracer_pointilles(120, -800, 0, -270, vertical=True)  # Sud
        self.tracer_pointilles(-120, -800, 0, -270, vertical=True)  # Sud
        self.tracer_pointilles(-120, 320, 0, 1000, vertical=True)  # Nord
        self.tracer_pointilles(120, 320, 0, 1000, vertical=True)  # Nord

        turtle.update()