#!/usr/bin/env python3
"""
Simulateur de caméra IP — Formation ABC-I / CRM Mulhouse.

Permet de faire fonctionner test_camera.py sans aucune caméra, entièrement
depuis Thonny. Il fait deux choses :

  1. il fabrique un fichier vidéo « camera_simulee.mp4 » qui remplace le flux ;
  2. il ouvre deux ports réseau, pour que les tests réseau répondent.

MODE D'EMPLOI
-------------
Dans la plupart des cas, il n'y a RIEN à faire avec ce fichier : il suffit de
le placer à côté de test_camera.py. Quand test_camera.py est mis en mode
simulation (une seule ligne à modifier), il démarre lui-même ce simulateur.

Ce fichier peut aussi être lancé seul (F5) : il fabrique alors la vidéo et
ouvre les ports, puis attend. C'est utile pour observer le fonctionnement,
ou pour simuler la caméra depuis un autre poste du réseau.

Note : Thonny n'exécute qu'un seul programme à la fois. Il n'est donc pas
possible de lancer ce simulateur et test_camera.py dans deux fenêtres du
même Thonny — c'est précisément pour cette raison que test_camera.py sait
démarrer le simulateur tout seul.
"""

import os
import socket
import time
import threading
from datetime import datetime

# --------------------------------------------------------------------------
#  RÉGLAGES
# --------------------------------------------------------------------------

# Ports ouverts par le simulateur. Volontairement au-dessus de 1024 :
# sous Linux, les ports inférieurs (dont 88 et 888) sont réservés à
# l'administrateur, et Thonny tourne en utilisateur normal.
PORTS = [8088, 8888]

# Mis à True par test_camera.py : le simulateur se tait pour ne pas
# entrecouper la liste des résultats de test.
SILENCIEUX = False

FICHIER_VIDEO = "camera_simulee.mp4"
LARGEUR, HAUTEUR = 640, 480
IMAGES_PAR_SECONDE = 15
DUREE_SECONDES = 5

# Les ports sont surveillés par deux fils d'exécution parallèles. Sans verrou,
# leurs affichages se mélangeraient sur une même ligne.
_verrou = threading.Lock()


def dire(texte):
    """Affiche un message, sauf en mode silencieux, sans collision entre fils."""
    if SILENCIEUX:
        return
    with _verrou:
        print(texte)


# --------------------------------------------------------------------------
#  1. Fabrication de la vidéo
# --------------------------------------------------------------------------

def fabriquer_video():
    """Génère un petit film qui imite une scène surveillée : un rectangle
    qui se déplace, l'heure incrustée, et une zone de détection dessinée."""
    if os.path.exists(FICHIER_VIDEO):
        if not SILENCIEUX:
            print(f"Vidéo déjà présente : {FICHIER_VIDEO} (supprimer pour la refaire)")
        return True

    try:
        import cv2
        import numpy as np
    except ImportError:
        print("ÉCHEC : le module OpenCV (cv2) est nécessaire pour fabriquer la vidéo.")
        print("        Installer avec : sudo apt install python3-opencv")
        return False

    codec = cv2.VideoWriter_fourcc(*"mp4v")
    video = cv2.VideoWriter(FICHIER_VIDEO, codec, IMAGES_PAR_SECONDE,
                            (LARGEUR, HAUTEUR))
    if not video.isOpened():
        print("ÉCHEC : impossible de créer le fichier vidéo.")
        return False

    total = IMAGES_PAR_SECONDE * DUREE_SECONDES
    for numero in range(total):
        # Fond gris foncé
        image = np.full((HAUTEUR, LARGEUR, 3), 45, dtype=np.uint8)

        # Zone de détection, comme celle réglée dans la caméra (§ 5.1 du guide)
        cv2.rectangle(image, (60, 120), (580, 400), (120, 120, 120), 1)
        cv2.putText(image, "zone de detection", (62, 115),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.45, (120, 120, 120), 1)

        # « Personne » qui traverse la zone de gauche à droite
        progression = numero / max(total - 1, 1)
        x = int(80 + progression * 380)
        cv2.rectangle(image, (x, 210), (x + 70, 380), (65, 105, 237), -1)
        cv2.circle(image, (x + 35, 185), 28, (65, 105, 237), -1)

        # Bandeau du haut : titre et horodatage, comme une vraie caméra.
        # Attention : OpenCV attend les couleurs en BGR et non en RGB.
        # Ici le bleu marine de la charte CRM (#1B296A) s'écrit (106, 41, 27).
        cv2.rectangle(image, (0, 0), (LARGEUR, 42), (106, 41, 27), -1)
        cv2.putText(image, "CAMERA SIMULEE - ABC-I", (12, 28),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.62, (255, 255, 255), 1)
        horodatage = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        cv2.putText(image, horodatage, (LARGEUR - 190, 28),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

        video.write(image)

    video.release()
    taille = os.path.getsize(FICHIER_VIDEO) // 1024
    if not SILENCIEUX:
        print(f"Vidéo créée : {FICHIER_VIDEO} "
              f"({LARGEUR}x{HAUTEUR}, {DUREE_SECONDES} s, {taille} Ko)")
    return True


# --------------------------------------------------------------------------
#  2. Ouverture des ports
# --------------------------------------------------------------------------

def ouvrir_port(port, arret):
    """Met un port en écoute et signale chaque connexion reçue."""
    serveur = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    serveur.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    try:
        serveur.bind(("0.0.0.0", port))
    except PermissionError:
        print(f"ÉCHEC port {port} : réservé à l'administrateur. "
              f"En choisir un au-dessus de 1024.")
        return
    except OSError as erreur:
        print(f"ÉCHEC port {port} : {erreur}")
        return

    serveur.listen(5)
    serveur.settimeout(0.5)
    dire(f"Port {port} en écoute.")

    while not arret.is_set():
        try:
            connexion, origine = serveur.accept()
        except socket.timeout:
            continue
        except OSError:
            break
        heure = datetime.now().strftime("%H:%M:%S")
        dire(f"  [{heure}] port {port} : connexion de {origine[0]}")
        connexion.close()

    serveur.close()


def demarrer_en_arriere_plan():
    """Ouvre les ports sans bloquer, et rend la main tout de suite.

    C'est ce qu'appelle test_camera.py en mode simulation : les ports sont
    ouverts dans le même programme, ce qui évite d'avoir à lancer deux
    programmes en même temps — impossible dans une seule fenêtre Thonny.

    Renvoie l'objet qui permet de tout arrêter (arret.set()).
    """
    arret = threading.Event()
    for port in PORTS:
        fil = threading.Thread(target=ouvrir_port, args=(port, arret), daemon=True)
        fil.start()
    return arret


# --------------------------------------------------------------------------
#  Programme principal
# --------------------------------------------------------------------------

def main():
    print("=" * 62)
    print("  Simulateur de caméra IP — Formation ABC-I")
    print("=" * 62)
    print()

    print("1. Préparation de la vidéo")
    print("-" * 26)
    if not fabriquer_video():
        return

    print()
    print("2. Ouverture des ports")
    print("-" * 22)

    arret = threading.Event()
    fils = []
    for port in PORTS:
        fil = threading.Thread(target=ouvrir_port, args=(port, arret), daemon=True)
        fil.start()
        fils.append(fil)

    # Laisse les fils annoncer « Port … en écoute » avant la suite du texte,
    # sinon les deux affichages s'entremêlent.
    time.sleep(0.6)

    print()
    print("Simulateur en marche : la vidéo est prête et les ports sont ouverts.")
    print()
    print("Rappel : Thonny n'exécute qu'un seul programme à la fois. Ne pas")
    print("lancer test_camera.py depuis ce même Thonny, cela arrêterait le")
    print("simulateur. Pour tester sans caméra, il suffit d'ouvrir")
    print("test_camera.py et d'y mettre :")
    print()
    print(f'    SOURCE_TEST = "{FICHIER_VIDEO}"')
    print()
    print("test_camera.py démarre alors ce simulateur lui-même. Ce programme-ci")
    print("n'est utile que pour observer, ou pour simuler depuis un autre poste.")
    print("Pour arrêter : bouton Stop de Thonny, ou Ctrl+C dans un terminal.")

    try:
        for fil in fils:
            while fil.is_alive():
                fil.join(timeout=0.5)
    except KeyboardInterrupt:
        pass
    finally:
        arret.set()
        print("\nSimulateur arrêté.")


if __name__ == "__main__":
    main()
