class ScenarioManager:
    def __init__(self):
        self.modes = ["NORMAL", "HEURE_DE_POINTE", "NUIT", "MANUEL"]
        self.actuel = 0

    def suivant(self):
        self.actuel = (self.actuel + 1) % len(self.modes)
        return self.modes[self.actuel]

    def obtenir_config(self, mode):
        configs = {
            "NORMAL": {
                "vitesse": 15,
                "couleur_fond": "#228B22",
                "v_vert": 30000,
                "v_orange": 2000,
                "v_rouge": 30000
            },
            "HEURE_DE_POINTE": {
                "vitesse": 12, # Vitesse réduite (flux dense)
                "couleur_fond": "#7FB55A",
                "v_vert": 16000,
                "v_orange": 1000,
                "v_rouge": 9000
            },
            "NUIT": {
                "vitesse": 18,
                "couleur_fond": "#001a00",
                # On ajoute ces clés pour éviter le KeyError, même si NUIT a sa propre boucle
                "v_vert": 0,
                "v_orange": 700,
                "v_rouge": 0
            },
            "MANUEL": {
                "vitesse": 15,
                "couleur_fond": "#2F4F4F",
                "v_vert": 0,
                "v_orange": 0,
                "v_rouge": 0
            }
        }
        return configs.get(mode, configs["NORMAL"])

    @staticmethod
    def calculer_duree_feu(config, nb_voitures):
        vert_base = config["v_vert"]

        if nb_voitures > 20:
            return min(vert_base + 10000, 60000)
        elif nb_voitures > 10:
            return vert_base
        else:
            return max(vert_base - 8000, 15000)