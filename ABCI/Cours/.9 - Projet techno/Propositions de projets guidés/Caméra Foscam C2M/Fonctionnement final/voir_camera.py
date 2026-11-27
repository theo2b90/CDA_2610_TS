#!/usr/bin/env python3
"""
Visualiser et enregistrer une caméra IP — Formation ABC-I / CRM Mulhouse.

Ouvre une fenêtre montrant la caméra en direct, et permet d'enregistrer la
séquence dans un fichier vidéo.

Touches, une fois la fenêtre ouverte :
    E        démarrer / arrêter l'enregistrement
    C        prendre une photo (capture d'image)
    Q ou ÉCHAP   quitter

Utilisation :
    python3 voir_camera.py

SANS CAMÉRA : mettre SOURCE_TEST = "camera_simulee.mp4" ci-dessous et placer
simulateur_camera.py dans le même dossier, exactement comme pour test_camera.py.

Nécessite OpenCV :  sudo apt install python3-opencv
"""

import os
import sys
import time
from datetime import datetime
from urllib.parse import quote

# --------------------------------------------------------------------------
#  RÉGLAGES — la seule partie à modifier
# --------------------------------------------------------------------------

ADRESSE = "192.168.1.42"           # adresse IP de la caméra
UTILISATEUR = "formation"          # compte créé à la mise en service
MOT_DE_PASSE = "MotDePasse2026"    # mot de passe de ce compte

PORT_RTSP = 88                     # port du flux vidéo (88 sur Foscam C2M)
FLUX = "videoMain"                 # videoMain = pleine résolution, videoSub = allégé

DOSSIER_VIDEOS = "enregistrements"  # où sont rangées les séquences
DOSSIER_CAPTURES = "captures"       # où sont rangées les photos

ENREGISTRER_AU_DEMARRAGE = False   # True : commence à enregistrer tout de suite
DUREE_MAX_SECONDES = 300           # arrêt automatique de sécurité (0 = illimité)

# Mode simulation, pour travailler sans caméra :
#   None                   → vraie caméra, flux RTSP
#   "camera_simulee.mp4"   → lit la vidéo du simulateur, en boucle
#   0                      → webcam du PC
SOURCE_TEST = None

# --------------------------------------------------------------------------

os.environ.setdefault("OPENCV_FFMPEG_CAPTURE_OPTIONS", "rtsp_transport;tcp")

NOM_FENETRE = "Camera - Formation ABC-I"
NAVY = (106, 41, 27)      # #1B296A en BGR (OpenCV n'utilise pas le RGB)
BLANC = (255, 255, 255)
ROUGE = (60, 60, 230)


def url_flux():
    """Construit l'URL RTSP en encodant les identifiants : un mot de passe
    contenant @ ou : casserait l'URL sans cette précaution."""
    return (f"rtsp://{quote(UTILISATEUR, safe='')}:{quote(MOT_DE_PASSE, safe='')}"
            f"@{ADRESSE}:{PORT_RTSP}/{FLUX}")


def camera_joignable():
    """Vérifie que la caméra répond, avant d'ouvrir le flux.

    Sans ce contrôle, OpenCV met une trentaine de secondes à abandonner sur une
    caméra absente, en donnant l'impression que le programme est figé.
    """
    import socket
    try:
        connexion = socket.create_connection((ADRESSE, PORT_RTSP), timeout=3)
        connexion.close()
        return True
    except OSError:
        return False


def preparer_source():
    """Renvoie (source, description) selon le mode choisi."""
    if SOURCE_TEST is None:
        if not camera_joignable():
            print(f"ÉCHEC : aucune réponse de {ADRESSE} sur le port {PORT_RTSP}.")
            print("        Vérifier l'adresse et le câble, ou lancer test_camera.py")
            print("        pour un diagnostic complet.")
            print("        Sans caméra : mettre SOURCE_TEST sur le fichier de simulation.")
            return None, None
        return url_flux(), f"caméra {ADRESSE}"
    if SOURCE_TEST == 0:
        return 0, "webcam du PC"

    # Mode simulation : on s'appuie sur le simulateur, comme test_camera.py
    try:
        import simulateur_camera
        simulateur_camera.SILENCIEUX = True
        if not os.path.exists(SOURCE_TEST):
            print("Fabrication de la vidéo de simulation…")
            simulateur_camera.SILENCIEUX = False
            simulateur_camera.fabriquer_video()
            simulateur_camera.SILENCIEUX = True
    except ImportError:
        if not os.path.exists(SOURCE_TEST):
            print("ERREUR : ni le fichier vidéo ni simulateur_camera.py ne sont présents.")
            return None, None
    return SOURCE_TEST, f"simulation ({SOURCE_TEST})"


def determiner_fps(capture, source):
    """Trouve la cadence à utiliser pour l'enregistrement.

    Une cadence fausse donne une vidéo qui défile trop vite ou trop lentement.
    Beaucoup de caméras RTSP ne l'annoncent pas correctement : dans ce cas on
    la mesure sur quelques images réellement reçues.
    """
    import cv2

    annoncee = capture.get(cv2.CAP_PROP_FPS)
    if 1 <= annoncee <= 120:
        return round(annoncee, 2), "annoncée par la source"

    # Un fichier se lit aussi vite que le disque : mesurer n'aurait aucun sens.
    if isinstance(source, str) and not source.startswith("rtsp://"):
        return 15.0, "valeur par défaut (fichier)"

    debut = time.time()
    lues = 0
    while lues < 30 and time.time() - debut < 3:
        if capture.read()[0]:
            lues += 1
    ecoule = time.time() - debut
    if lues >= 5 and ecoule > 0.5:
        return round(lues / ecoule, 2), "mesurée sur le flux"
    return 15.0, "valeur par défaut"


def bandeau(image, texte_gauche):
    """Incruste un bandeau haut avec le nom et l'heure, comme une vraie caméra.
    Ce bandeau fait partie de l'image enregistrée."""
    import cv2

    hauteur, largeur = image.shape[:2]
    cv2.rectangle(image, (0, 0), (largeur, 34), NAVY, -1)
    cv2.putText(image, texte_gauche, (10, 23),
                cv2.FONT_HERSHEY_SIMPLEX, 0.55, BLANC, 1, cv2.LINE_AA)
    horodatage = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    cv2.putText(image, horodatage, (largeur - 195, 23),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, BLANC, 1, cv2.LINE_AA)
    return image


def incrustation_ecran(image, enregistre, secondes):
    """Ajoute le témoin REC et le rappel des touches. Uniquement à l'écran :
    ces éléments ne sont pas enregistrés dans la vidéo."""
    import cv2

    hauteur, largeur = image.shape[:2]
    if enregistre:
        cv2.circle(image, (18, 52), 7, ROUGE, -1)
        duree = f"REC  {int(secondes) // 60:02d}:{int(secondes) % 60:02d}"
        cv2.putText(image, duree, (32, 58), cv2.FONT_HERSHEY_SIMPLEX,
                    0.55, ROUGE, 2, cv2.LINE_AA)
    cv2.putText(image, "E enregistrer   C photo   Q quitter",
                (10, hauteur - 12), cv2.FONT_HERSHEY_SIMPLEX, 0.45,
                BLANC, 1, cv2.LINE_AA)
    return image


def ouvrir_enregistrement(largeur, hauteur, fps):
    """Crée le fichier vidéo et renvoie (writer, chemin)."""
    import cv2

    os.makedirs(DOSSIER_VIDEOS, exist_ok=True)
    horodatage = datetime.now().strftime("%Y%m%d_%H%M%S")
    chemin = os.path.join(DOSSIER_VIDEOS, f"enregistrement_{horodatage}.mp4")
    writer = cv2.VideoWriter(chemin, cv2.VideoWriter_fourcc(*"mp4v"),
                             fps, (largeur, hauteur))
    if not writer.isOpened():
        print("ERREUR : impossible de créer le fichier vidéo.")
        return None, None
    return writer, chemin


def main():
    try:
        import cv2
    except ImportError:
        print("ERREUR : le module OpenCV (cv2) est introuvable.")
        print("         Installer avec : sudo apt install python3-opencv")
        print("         Sous Thonny : menu Outils > Gérer les paquets…")
        return 1

    source, description = preparer_source()
    if source is None:
        return 1

    print(f"Ouverture de la source : {description}")
    capture = cv2.VideoCapture(source)
    if not capture.isOpened():
        print("ÉCHEC : impossible d'ouvrir la source.")
        print("        Vérifier l'adresse, les identifiants et le port,")
        print("        ou lancer d'abord test_camera.py pour un diagnostic.")
        return 1

    fps, origine_fps = determiner_fps(capture, source)
    largeur = int(capture.get(cv2.CAP_PROP_FRAME_WIDTH)) or 640
    hauteur = int(capture.get(cv2.CAP_PROP_FRAME_HEIGHT)) or 480
    print(f"Image : {largeur} × {hauteur} — {fps} images/s ({origine_fps})")

    # Certaines installations d'OpenCV n'ont pas d'interface graphique
    # (paquet « headless ») : on enregistre alors sans fenêtre.
    affichage = True
    try:
        cv2.namedWindow(NOM_FENETRE, cv2.WINDOW_AUTOSIZE)
    except cv2.error:
        affichage = False
        print("Cette version d'OpenCV n'a pas d'interface graphique :")
        print("l'enregistrement se fera sans fenêtre.")

    writer, chemin_video = (None, None)
    debut_enregistrement = 0.0
    photos = 0
    depart = time.time()

    if ENREGISTRER_AU_DEMARRAGE or not affichage:
        writer, chemin_video = ouvrir_enregistrement(largeur, hauteur, fps)
        debut_enregistrement = time.time()
        if writer:
            print(f"Enregistrement en cours : {chemin_video}")

    print("Touches : E enregistrer · C photo · Q quitter")
    if not affichage:
        limite = DUREE_MAX_SECONDES or 30
        print(f"Sans fenêtre, arrêt automatique après {limite} s (Ctrl+C pour interrompre).")

    # Un fichier se lit à la vitesse du disque : sans cadençage, la simulation
    # défilerait en accéléré et la vidéo enregistrée serait inexploitable.
    # Un flux RTSP, lui, est déjà cadencé par la caméra.
    est_fichier = isinstance(source, str) and not source.startswith("rtsp://")

    try:
        while True:
            debut_tour = time.time()
            lu, image = capture.read()
            if not lu or image is None:
                # En simulation le fichier se termine : on le relit en boucle.
                if est_fichier:
                    capture.set(cv2.CAP_PROP_POS_FRAMES, 0)
                    continue
                print("Le flux s'est interrompu.")
                break

            image = bandeau(image, description)

            if writer is not None:
                writer.write(image)

            secondes = time.time() - debut_enregistrement if writer else 0

            if affichage:
                apercu = incrustation_ecran(image.copy(), writer is not None, secondes)
                cv2.imshow(NOM_FENETRE, apercu)
                touche = cv2.waitKey(1) & 0xFF
                if touche in (ord("q"), 27):
                    break
                if touche == ord("e"):
                    if writer is None:
                        writer, chemin_video = ouvrir_enregistrement(largeur, hauteur, fps)
                        debut_enregistrement = time.time()
                        if writer:
                            print(f"Enregistrement démarré : {chemin_video}")
                    else:
                        writer.release()
                        writer = None
                        print(f"Enregistrement arrêté ({int(secondes)} s) : {chemin_video}")
                if touche == ord("c"):
                    os.makedirs(DOSSIER_CAPTURES, exist_ok=True)
                    nom = datetime.now().strftime("photo_%Y%m%d_%H%M%S.jpg")
                    cv2.imwrite(os.path.join(DOSSIER_CAPTURES, nom), image)
                    photos += 1
                    print(f"Photo enregistrée : {nom}")
            # Cadençage : uniquement pour les sources fichier (voir plus haut).
            if est_fichier:
                reste = (1 / max(fps, 1)) - (time.time() - debut_tour)
                if reste > 0:
                    time.sleep(reste)
            elif not affichage:
                time.sleep(1 / max(fps, 1))

            limite = DUREE_MAX_SECONDES or (30 if not affichage else 0)
            if limite and time.time() - depart > limite:
                print(f"Durée maximale atteinte ({limite} s).")
                break

    except KeyboardInterrupt:
        print("\nInterrompu au clavier.")

    finally:
        if writer is not None:
            writer.release()
        capture.release()
        if affichage:
            cv2.destroyAllWindows()

    print()
    print("Bilan")
    print("-----")
    if chemin_video and os.path.exists(chemin_video):
        taille = os.path.getsize(chemin_video) // 1024
        print(f"Séquence enregistrée : {chemin_video} ({taille} Ko)")
    else:
        print("Aucune séquence enregistrée.")
    if photos:
        print(f"Photos prises : {photos} (dossier « {DOSSIER_CAPTURES} »)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
