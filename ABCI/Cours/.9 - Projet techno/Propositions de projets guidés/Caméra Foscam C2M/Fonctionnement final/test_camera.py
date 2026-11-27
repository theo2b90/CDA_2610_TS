#!/usr/bin/env python3
"""
Test de bout en bout d'une caméra IP — Formation ABC-I / CRM Mulhouse.

Vérifie dans l'ordre : le réseau, le port RTSP, le port ONVIF, l'ouverture du
flux vidéo, puis enregistre une image sur le disque pour prouver que la chaîne
complète fonctionne.

Utilisation :
    python3 test_camera.py              # tests + enregistrement d'une image
    python3 test_camera.py --afficher   # idem, avec la vidéo à l'écran (Q pour quitter)

SANS CAMÉRA : mettre SOURCE_TEST = "camera_simulee.mp4" ci-dessous, et placer
simulateur_camera.py dans le même dossier. Ce programme démarre alors le
simulateur tout seul : une seule ligne à modifier, un seul lancement (F5).

Les tests réseau fonctionnent sans OpenCV. Seuls les deux derniers
(ouverture du flux et capture d'image) nécessitent le module cv2 :
    sudo apt install python3-opencv
"""

import os
import socket
import sys
import time
from datetime import datetime
from urllib.parse import quote

# --------------------------------------------------------------------------
#  RÉGLAGES — la seule partie à modifier
# --------------------------------------------------------------------------

ADRESSE = "192.168.1.42"          # adresse IP de la caméra
UTILISATEUR = "formation"          # compte créé à la mise en service
MOT_DE_PASSE = "MotDePasse2026"    # mot de passe de ce compte

PORT_RTSP = 88                     # port du flux vidéo (88 sur Foscam C2M)
PORT_ONVIF = 888                   # port ONVIF (888 sur Foscam C2M)
FLUX = "videoMain"                 # videoMain = pleine résolution, videoSub = allégé

DOSSIER_CAPTURES = "captures"      # dossier où sont rangées les images
DELAI = 3                          # secondes avant d'abandonner un test réseau

# Mode simulation, pour travailler sans caméra :
#   None                   → caméra réelle, flux RTSP  (fonctionnement normal)
#   "camera_simulee.mp4"   → simulation complète : le programme démarre lui-même
#                            le simulateur (fichier simulateur_camera.py, à
#                            placer dans le même dossier), fabrique la vidéo si
#                            elle manque, ouvre les ports, puis teste le tout.
#                            C'est la SEULE ligne à modifier : l'adresse et les
#                            ports sont ajustés automatiquement.
#   0                      → lit la webcam du PC (les tests réseau sont ignorés)
SOURCE_TEST = None

# Adresse et ports utilisés quand SOURCE_TEST désigne un fichier vidéo.
ADRESSE_SIMULATION = "127.0.0.1"
PORTS_SIMULATION = (8088, 8888)   # au-dessus de 1024 : pas besoin d'être administrateur

# --------------------------------------------------------------------------
#  Affichage
# --------------------------------------------------------------------------

# Le transport TCP est plus fiable que l'UDP par défaut pour le RTSP.
# À définir avant le premier import de cv2 pour être pris en compte.
os.environ.setdefault("OPENCV_FFMPEG_CAPTURE_OPTIONS", "rtsp_transport;tcp")

resultats = []


def titre(texte):
    print()
    print(texte)
    print("-" * len(texte))


def verdict(ok, libelle, detail=""):
    """Affiche le résultat d'un test et le mémorise pour le bilan final."""
    marque = "[ OK ]" if ok else "[ÉCHEC]"
    ligne = f"{marque} {libelle}"
    if detail:
        ligne += f" — {detail}"
    print(ligne)
    resultats.append((ok, libelle))
    return ok


def url_flux():
    """Construit l'URL RTSP. Les identifiants sont encodés : un mot de passe
    contenant @ ou : casserait l'URL sans cette précaution."""
    utilisateur = quote(UTILISATEUR, safe="")
    motdepasse = quote(MOT_DE_PASSE, safe="")
    return f"rtsp://{utilisateur}:{motdepasse}@{ADRESSE}:{PORT_RTSP}/{FLUX}"


# --------------------------------------------------------------------------
#  Tests
# --------------------------------------------------------------------------

def tester_port(adresse, port, libelle):
    """Vérifie qu'un service répond sur un port donné."""
    try:
        connexion = socket.create_connection((adresse, port), timeout=DELAI)
        connexion.close()
        return verdict(True, libelle)
    except socket.timeout:
        return verdict(False, libelle, "aucune réponse (délai dépassé)")
    except OSError as erreur:
        return verdict(False, libelle, str(erreur))


def tester_flux(url, afficher=False):
    """Ouvre le flux vidéo, lit une image et l'enregistre sur le disque."""
    try:
        import cv2
    except ImportError:
        verdict(False, "Module OpenCV (cv2) disponible",
                "installer avec : sudo apt install python3-opencv")
        return False

    verdict(True, "Module OpenCV (cv2) disponible", f"version {cv2.__version__}")

    capture = cv2.VideoCapture(url)
    if not capture.isOpened():
        verdict(False, "Ouverture du flux vidéo",
                "identifiants incorrects, ou chemin de flux inexact")
        capture.release()
        return False
    verdict(True, "Ouverture du flux vidéo")

    # La première image arrive parfois vide : on laisse quelques tentatives.
    image = None
    for _ in range(10):
        lu, trame = capture.read()
        if lu and trame is not None:
            image = trame
            break

    if image is None:
        verdict(False, "Réception d'une image")
        capture.release()
        return False

    hauteur, largeur = image.shape[:2]
    verdict(True, "Réception d'une image", f"{largeur} × {hauteur} pixels")

    os.makedirs(DOSSIER_CAPTURES, exist_ok=True)
    horodatage = datetime.now().strftime("%Y%m%d_%H%M%S")
    chemin = os.path.join(DOSSIER_CAPTURES, f"capture_{horodatage}.jpg")
    enregistre = cv2.imwrite(chemin, image)
    verdict(enregistre, "Enregistrement de l'image sur le disque", chemin)

    if afficher:
        print("\nFenêtre vidéo ouverte — appuyer sur Q pour quitter.")
        try:
            while True:
                lu, trame = capture.read()
                if not lu:
                    break
                cv2.imshow("Camera - Formation ABC-I", trame)
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break
            cv2.destroyAllWindows()
        except cv2.error:
            # Cas de la variante « headless » d'OpenCV, sans interface graphique.
            print("Affichage impossible : cette version d'OpenCV n'a pas d'interface "
                  "graphique (paquet headless). Les tests restent valides.")

    capture.release()
    return enregistre


# --------------------------------------------------------------------------
#  Programme principal
# --------------------------------------------------------------------------

def demarrer_simulateur():
    """Démarre le simulateur dans ce même programme (mode simulation).

    Thonny n'exécutant qu'un seul programme à la fois, on ne peut pas lancer
    simulateur_camera.py dans une fenêtre et test_camera.py dans une autre :
    la seconde exécution arrêterait la première. On importe donc le simulateur
    ici, et ses ports s'ouvrent dans des fils d'exécution parallèles.

    Renvoie (adresse, port_rtsp, port_onvif) ou None si le démarrage a échoué.
    """
    try:
        import simulateur_camera
    except ImportError:
        verdict(False, "Démarrage du simulateur",
                "placer simulateur_camera.py dans le même dossier que ce fichier")
        return None

    simulateur_camera.SILENCIEUX = True   # ne pas entrecouper la liste des tests
    if not simulateur_camera.fabriquer_video():
        verdict(False, "Démarrage du simulateur", "vidéo non fabriquée")
        return None

    simulateur_camera.PORTS = list(PORTS_SIMULATION)
    simulateur_camera.demarrer_en_arriere_plan()
    time.sleep(0.6)   # laisse aux ports le temps de s'ouvrir

    verdict(True, "Démarrage du simulateur",
            f"ports {PORTS_SIMULATION[0]} et {PORTS_SIMULATION[1]}")
    return ADRESSE_SIMULATION, PORTS_SIMULATION[0], PORTS_SIMULATION[1]


def main():
    afficher = "--afficher" in sys.argv
    adresse, port_rtsp, port_onvif = ADRESSE, PORT_RTSP, PORT_ONVIF

    print("=" * 62)
    if SOURCE_TEST is None:
        print(f"  Test de la caméra {ADRESSE} — {datetime.now():%d/%m/%Y à %H:%M:%S}")
    else:
        print(f"  Test en MODE SIMULATION — {datetime.now():%d/%m/%Y à %H:%M:%S}")
    print("=" * 62)

    # En simulation sur fichier vidéo, on démarre le simulateur intégré.
    if isinstance(SOURCE_TEST, str):
        titre("0. Simulateur")
        reglages = demarrer_simulateur()
        if reglages is None:
            titre("Bilan")
            print("Le simulateur n'a pas pu démarrer : voir le message ci-dessus.")
            return 1
        adresse, port_rtsp, port_onvif = reglages

    titre("1. Réseau")
    if SOURCE_TEST == 0:
        print("Test ignoré : la webcam n'utilise pas le réseau.")
        port_ouvert = False
    else:
        port_ouvert = tester_port(adresse, port_rtsp, f"Port RTSP {port_rtsp} joignable")
        tester_port(adresse, port_onvif, f"Port ONVIF {port_onvif} joignable")

    titre("2. Flux vidéo")
    if SOURCE_TEST is not None:
        print(f"Source utilisée : {SOURCE_TEST!r}")
        tester_flux(SOURCE_TEST, afficher=afficher)
    elif port_ouvert:
        print(f"URL utilisée : rtsp://{UTILISATEUR}:*****@{ADRESSE}:{PORT_RTSP}/{FLUX}")
        tester_flux(url_flux(), afficher=afficher)
    else:
        print("Test ignoré : la caméra ne répond pas sur le réseau.")
        print("Sans caméra, passer en mode simulation : voir SOURCE_TEST en haut du fichier.")

    # Bilan
    titre("Bilan")
    echecs = [libelle for ok, libelle in resultats if not ok]
    if not echecs:
        print(f"Tout fonctionne : {len(resultats)} tests réussis.")
        print(f"L'image est dans le dossier « {DOSSIER_CAPTURES} ».")
        return 0

    print(f"{len(resultats) - len(echecs)} test(s) réussi(s), {len(echecs)} en échec :")
    for libelle in echecs:
        print(f"  - {libelle}")
    print()
    print("Pistes, dans l'ordre où les vérifier :")
    print("  1. L'adresse IP est-elle la bonne ?      (guide § 4.1 et 11.2)")
    print("  2. Les ports 88 et 888 sont-ils activés ? (guide § 4.2)")
    print("  3. Le compte et le mot de passe ?         (guide § 3.2)")
    print("  4. Le flux s'ouvre-t-il dans VLC ?        (guide § 7.1)")
    return 1


if __name__ == "__main__":
    sys.exit(main())
