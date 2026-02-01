import logger
from scenarios import ScenarioManager
class GestionnaireFeux:
    def __init__(self, feux):
        self.feux = feux  # Reçoit le dictionnaire des feux du main
        self.phase = 0
        self.clignotement_nuit = False

    def reinitialiser_feux(self):
        """Remet tous les feux à l'état initial (Rouge)"""
        for nom, feu in self.feux.items():
            feu.etat = "ROUGE"
            feu.temps_dans_etat = 0
        # On peut forcer un axe spécifique au vert pour démarrer proprement
        if "gauche" in self.feux:
            self.feux["gauche"].etat = "VERT"
            self.feux["droite"].etat = "VERT"

    def mettre_a_jour(self, mode, config, nb_voitures=0, voitures_en_cours=None):
        if mode == "NUIT":
            self.gerer_mode_nuit()
            return 700
        elif mode == "MANUEL":
            return None
        else:
            return self.gerer_cycle_automatique(config, nb_voitures, voitures_en_cours)

    def gerer_mode_nuit(self):
        """Fait clignoter les feux en orange"""
        self.clignotement_nuit = not self.clignotement_nuit
        etat = "ORANGE" if self.clignotement_nuit else "OFF"
        for f in self.feux.values():
            f.etat = etat

    def gerer_cycle_automatique(self, config, nb_voitures, voitures_en_cours):
        # Si on est sur une phase qui passe une voie au vert
        # On vérifie si le carrefour est libre
        if self.phase in [1, 3]:  # les phases VERT
            carrefour_occupe = any(v.dans_carrefour() for v in voitures_en_cours)
            if carrefour_occupe:
                # On garde la phase précédente, et on retarde le timer
                return 500  # petite attente avant de retester

        self.phase = (self.phase + 1) % 4
        duree_vert = ScenarioManager.calculer_duree_feu(config, nb_voitures)

        if self.phase == 0:
            self.set_etats("ORANGE", "ROUGE")
            return config["v_orange"]
        elif self.phase == 1:
            self.set_etats("ROUGE", "VERT")
            return duree_vert
        elif self.phase == 2:
            self.set_etats("ROUGE", "ORANGE")
            return config["v_orange"]
        else:
            self.set_etats("VERT", "ROUGE")
            return duree_vert

    def set_etats(self, etat_verti, etat_horiz):
        """Applique les états aux feux selon leur axe"""
        self.feux["haut"].etat = self.feux["bas"].etat = etat_verti
        self.feux["gauche"].etat = self.feux["droite"].etat = etat_horiz
        logger.log_bdd(type_act="FEU", act="Changement de phase", feu=f"V:{etat_verti}/H:{etat_horiz}")

    def basculer_manuel(self):
        """Logique simplifiée pour le clic en mode manuel"""
        self.phase = (self.phase + 1) % 2
        if self.phase == 0:
            self.set_etats("VERT", "ROUGE")
        else:
            self.set_etats("ROUGE", "VERT")

    def reinitialiser(self):
        # On ne remet pas la phase à 0 brutalement si on est déjà en cycle
        # On s'assure juste que les feux sortent du mode clignotant NUIT
        self.clignotement_nuit = False
        # On laisse le cycle naturel reprendre là où il en était
    def dessiner_tous(self, turtle_obj):
        for f in self.feux.values():
            f.dessiner(turtle_obj)