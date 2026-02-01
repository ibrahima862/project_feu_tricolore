import turtle
import turtle_scene
import gui
import scenarios
import gestionnaire_trafic
import controleur_feux
import traffic_light
import logger


class Simulation:
    def __init__(self):
        self.screen = turtle.Screen()
        self.screen.setup(width=1.0, height=1.0)
        self.screen.tracer(0)
        self.screen.bgcolor("#7FB55A")
        self.boucle_lancee = False

        # Turtles d'affichage
        self.t_decor = turtle.Turtle()
        self.t_voitures = turtle.Turtle()
        self.t_feux = turtle.Turtle()
        self.t_texte = turtle.Turtle()
        self.t_texte.hideturtle()
        # Objets Feux
        feux_obj = {
            "haut": traffic_light.FeuTricolore(-260, 320, "vertical"),
            "bas": traffic_light.FeuTricolore(230, -260, "vertical"),
            "gauche": traffic_light.FeuTricolore(-320, -260, "horizontal"),
            "droite": traffic_light.FeuTricolore(260, 230, "horizontal")
        }

        self.en_cours = False
        self.mode_actuel = "NORMAL"
        self.vitesse_globale = 15
        # Modules
        self.scene = turtle_scene.Scene(self.t_decor)
        self.interface = gui.GUI(self.gerer_commandes)
        self.gestionnaire_scenarios = scenarios.ScenarioManager()
        self.trafic = gestionnaire_trafic.TraficManager()
        self.controleur_feux = controleur_feux.GestionnaireFeux(feux_obj)

    def gerer_commandes(self, nom_bouton):
        logger.log_bdd(type_act="BOUTON", act=f"Appui sur {nom_bouton}", scen=self.mode_actuel)
        if nom_bouton == "▶ PLAY":
            self.en_cours = True
        elif nom_bouton == "II PAUSE":
            self.en_cours = False
        elif nom_bouton == "X STOP":
            turtle.bye()
        elif nom_bouton == "⚙ SCENARIOS":
            self.mode_actuel = self.gestionnaire_scenarios.suivant()
            self.appliquer_config()
        elif nom_bouton == "🔄 RESET":
            self.reset_simulation()

    def reset_simulation(self):
        # 1. On vide la liste des voitures
        self.trafic.voitures = []
        # 2. On remet les feux à l'état initial
        self.controleur_feux.reinitialiser_feux()
        # 3. On réajuste le quota selon le mode actuel
        self.trafic.ajuster_quota(self.mode_actuel)
        # 4. On rafraîchit l'écran
        self.screen.update()
    # Dans main.py
    def appliquer_config(self):
        config = self.gestionnaire_scenarios.obtenir_config(self.mode_actuel)
        self.vitesse_globale = config["vitesse"]
        self.screen.bgcolor(config["couleur_fond"])
        # On ajuste les voitures
        self.trafic.ajuster_quota(self.mode_actuel)

        # On sort proprement du mode clignotant
        self.controleur_feux.clignotement_nuit = False

        # On force un rafraîchissement visuel pour que les voitures
        # voient immédiatement le nouvel état des feux
        self.t_texte.clear()
        self.t_texte.write(f"MODE : {self.mode_actuel}", align="center", font=("Arial", 20, "bold"))
        self.t_texte.color("white")
        self.t_texte.hideturtle()
        turtle.update()

    def boucle_feux(self):
        config = self.gestionnaire_scenarios.obtenir_config(self.mode_actuel)
        nb_voitures = self.trafic.compter_voitures()
        delai = self.controleur_feux.mettre_a_jour(
            self.mode_actuel,
            config,
            nb_voitures,
            self.trafic.voitures  # <--- on passe la liste réelle
        )
        self.screen.ontimer(self.boucle_feux, delai if delai else 1000)

    def animer(self):
        if self.en_cours:
            # On fige le rafraîchissement pendant les calculs
            self.screen.tracer(0)

            self.t_voitures.clear()
            self.t_feux.clear()

            # 1. Mise à jour logique (C'est ici que les logs se produisent)
            self.trafic.mettre_a_jour(self.controleur_feux.feux, self.mode_actuel, self.vitesse_globale)

            # 2. Dessin
            self.controleur_feux.dessiner_tous(self.t_feux)
            self.trafic.dessiner_tous(self.t_voitures)

            # 3. Rafraîchissement unique de l'écran
            self.screen.update()

        # On passe à 50ms pour laisser le temps à la BDD de respirer
        self.screen.ontimer(self.animer, 50)

    def lancer(self):
        logger.initialiser_bdd()
        self.scene.dessiner_carrefour()
        self.interface.tracer_interface()
        self.appliquer_config()

        def gerer_clic_global(x, y):
            self.interface.verifier_clic(x, y)
            if self.mode_actuel == "MANUEL":
                self.controleur_feux.basculer_manuel()

        self.screen.onclick(gerer_clic_global)

        # ON NE LANCE LA BOUCLE QU'UNE SEULE FOIS ICI
        if not self.boucle_lancee:
            self.boucle_feux()
            self.boucle_lancee = True

        self.animer()
        self.screen.mainloop()

if __name__ == "__main__":
    Simulation().lancer()