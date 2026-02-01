import sqlite3
from datetime import datetime

# Variable globale pour maintenir la connexion ouverte
_conn = None

def obtenir_connexion():
    global _conn
    if _conn is None:
        # On se connecte une seule fois
        _conn = sqlite3.connect('simulation_trafic.db')
    return _conn

def initialiser_bdd():
    # On utilise la connexion partagée
    conn = obtenir_connexion()
    cur = conn.cursor()
    # Table des voitures
    cur.execute('''CREATE TABLE IF NOT EXISTS voitures 
        (id_voiture TEXT PRIMARY KEY, couleur TEXT, date_apparition TEXT)''')
    # Table des logs
    cur.execute('''CREATE TABLE IF NOT EXISTS logs 
        (id INTEGER PRIMARY KEY AUTOINCREMENT, timestamp TEXT, type_action TEXT, 
         action TEXT, etat_feu TEXT, scenario TEXT, id_voiture TEXT, 
         pos_x REAL, pos_y REAL, vitesse REAL)''')
    conn.commit()
    # On ne ferme pas conn ici pour que log_bdd puisse l'utiliser

def log_bdd(type_act, act, feu="N/A", scen="N/A", v_id="N/A", x=0, y=0, vit=0):
    try:
        conn = obtenir_connexion()
        cur = conn.cursor()
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cur.execute('''INSERT INTO logs 
            (timestamp, type_action, action, etat_feu, scenario, id_voiture, pos_x, pos_y, vitesse) 
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)''',
            (ts, type_act, act, feu, scen, v_id, x, y, vit))
        conn.commit()
        # Le print permet de vérifier dans la console sans ralentir autant que l'écriture disque
        print(f"[BDD LOG] {type_act} | {v_id} | Action: {act} | Scenario: {scen} | x : {x} | y : {y} | vitesse: {vit}")
    except Exception as e:
        print(f"Erreur écriture BDD : {e}")