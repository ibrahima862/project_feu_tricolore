import random
import vehicules
import logger


class TraficManager:
    def __init__(self):
        self.voitures = []
        self.quotas = {
            "NORMAL": 12,  # Un peu moins pour la fluidité Turtle
            "HEURE_DE_POINTE": 25,
            "NUIT": 3,
            "MANUEL": 10
        }

    def ajuster_quota(self, mode):
        """Ajuste le nombre de voitures sans supprimer brutalement celles au milieu."""
        cible = self.quotas.get(mode, 10)
        # On ne supprime que si on dépasse vraiment beaucoup
        if len(self.voitures) > cible + 5:
            self.voitures = self.voitures[:cible]

        while len(self.voitures) < cible:
            self.ajouter_voiture(random.choice(["droite", "gauche", "haut", "bas"]))

    def ajouter_voiture(self, direction):
        dist = 1000  # Un peu moins loin pour éviter l'attente au début
        couleurs = ["#3498db", "#e74c3c", "#f1c40f", "#ecf0f1", "#e67e22", "#9b59b6"]
        v = vehicules.Voiture(0, 0, direction, random.choice(couleurs))

        # Positionnement selon la conduite à droite
        # OFFSET 125 correspond au centre de la voie de droite
        if direction == "droite":
            v.x, v.y = -dist, -125
        elif direction == "gauche":
            v.x, v.y = dist, 125
        elif direction == "bas":
            v.x, v.y = -125, dist
        elif direction == "haut":
            v.x, v.y = 125, -dist

        self.voitures.append(v)

    def recycler_voiture(self, v, mode):
        """Supprime et recrée proprement pour éviter les bugs de suivi."""
        if v in self.voitures:
            self.voitures.remove(v)

        # Log de sortie
        logger.log_bdd(type_act="VOITURE", act="Sortie", scen=mode, v_id=v.id,x=v.x,y=v.y,vit=v.vitesse_actuelle)

        # On n'en rajoute une que si on est sous le quota
        cible = self.quotas.get(mode, 10)
        if len(self.voitures) < cible:
            self.ajouter_voiture(random.choice(["droite", "gauche", "haut", "bas"]))

    def mettre_a_jour(self, feux, mode, v_globale):
        # 1. Spawn dynamique pour l'heure de pointe
        if mode == "HEURE_DE_POINTE" and len(self.voitures) < self.quotas[mode]:
            if random.random() < 0.08:
                self.ajouter_voiture(random.choice(["droite", "gauche", "haut", "bas"]))

        for v in self.voitures[:]:
            # --- A. ATTRIBUTION DU FEU ---
            f = self.attribuer_feu(v, feux)

            # --- B. GESTION DU MOUVEMENT ---
            # Si la voiture a déjà dépassé le carrefour (f est derrière elle)
            # ou si elle est encore loin.
            dist_feu = self.calculer_distance_relative_feu(v)

            # Si la voiture a dépassé la ligne de feu (distance négative)
            # On ne s'occupe plus du feu, mais toujours des collisions
            if dist_feu < -50:
                trop_proche = v.detecter_collision(self.voitures, 100)
                if trop_proche:
                    v.vitesse_actuelle = max(0, v.vitesse_actuelle - 2.0)
                else:
                    v_cible = v_globale * v.facteur_vitesse
                    v.vitesse_actuelle = min(v_cible, v.vitesse_actuelle + 0.8)

                v.tourner_si_necessaire()  # On vérifie le virage au centre
                v.appliquer_mouvement()
            else:
                # Sinon, la logique est dictée par le feu (avancer_avec_feu)
                v.avancer_avec_feu(f, v_globale, mode, self.voitures)

            # --- C. SORTIE ET RECYCLAGE ---
            if abs(v.x) > 1100 or abs(v.y) > 1100:
                self.recycler_voiture(v, mode)

    def compter_voitures(self):
        """Retourne le nombre actuel de voitures en circulation."""
        return len(self.voitures)
    def calculer_distance_relative_feu(self, v):
        """Calcule si le feu est devant (positif) ou derrière (négatif)."""
        if v.direction == "droite": return -200 - v.x
        if v.direction == "gauche": return v.x - 200
        if v.direction == "haut": return -200 - v.y
        if v.direction == "bas": return v.y - 200
        return 1000

    def attribuer_feu(self, v, feux):
        # Correction du mapping :
        # Une voiture qui va à "droite" (vers x+) regarde le feu placé à "gauche" de l'intersection
        mapping = {"droite": "gauche", "gauche": "droite", "bas": "haut", "haut": "bas"}
        return feux.get(mapping.get(v.direction))

    def dessiner_tous(self, turtle_obj):
        for v in self.voitures:
            v.dessiner(turtle_obj)