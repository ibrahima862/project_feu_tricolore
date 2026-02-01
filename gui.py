import turtle


class GUI:
    def __init__(self, callback_clic):
        self.t = turtle.Turtle()
        self.t.hideturtle()
        self.t.speed(0)  # Vitesse maximale pour le tracé
        self.callback = callback_clic
        self.boutons = []

    def rectangle_arrondi(self, x, y, w, h, r, couleur):
        """ Dessine un rectangle avec des coins arrondis et une ombre """
        # 1. Dessin de l'ombre (décalage de 3 pixels)
        self.t.penup()
        self.t.goto(x + 3, y - 3)
        self.t.color("#2c3e50")  # Gris foncé pour l'ombre
        self.t.begin_fill()
        self._tracer_forme_arrondie(w, h, r)
        self.t.end_fill()

        # 2. Dessin du bouton principal
        self.t.penup()
        self.t.goto(x, y)
        self.t.color("white", couleur)  # Bordure blanche, corps coloré
        self.t.pensize(3)
        self.t.pendown()
        self.t.begin_fill()
        self._tracer_forme_arrondie(w, h, r)
        self.t.end_fill()

    def _tracer_forme_arrondie(self, w, h, r):
        """ Logique interne pour les coins arrondis """
        for _ in range(2):
            self.t.forward(w - 2 * r)
            self.t.circle(r, 90)
            self.t.forward(h - 2 * r)
            self.t.circle(r, 90)

    def dessiner_bouton(self, x, y, w, h, texte, couleur):
        # On utilise un rayon de 15 pour l'arrondi
        self.rectangle_arrondi(x, y, w, h, 15, couleur)

        # Texte avec une police plus moderne
        self.t.penup()
        self.t.goto(x + (w - 25) / 2, y + h / 2 - 8)
        self.t.color("white")
        self.t.write(texte, align="center", font=("Verdana", 10, "bold"))

        # On mémorise la zone cliquable
        self.boutons.append({"x1": x, "y1": y, "x2": x + w, "y2": y + h, "nom": texte})

    def tracer_interface(self):
        self.t.clear()  # On efface l'ancienne interface
        self.boutons = []

        # Couleurs style "Flat Design"
        self.dessiner_bouton(550, -400, 110, 50, "▶ PLAY", "#27ae60")
        self.dessiner_bouton(680, -400, 110, 50, "II PAUSE", "#e67e22")
        self.dessiner_bouton(810, -400, 110, 50, "✖ STOP", "#c0392b")

        self.dessiner_bouton(550, -500, 140, 50, "⚙ SCENARIOS", "#2980b9")
        self.dessiner_bouton(710, -500, 110, 50, "🔄 RESET", "#8e44ad")

    def verifier_clic(self, x, y):
        for b in self.boutons:
            if b["x1"] <= x <= b["x2"] and b["y1"] <= y <= b["y2"]:
                self.callback(b["nom"])