# -*- coding: utf-8 -*-
"""TP-FOSCAM-01 — vérification des sept exercices.

    python3 test_tp.py

Aucune caméra n'est nécessaire : une petite vidéo de synthèse est fabriquée
au premier lancement. Écrivez une fonction, relancez, passez à la suivante.
"""

import datetime as dt
import importlib
import os
import shutil
import sys
import time

import cv2
import numpy as np

MODULE = sys.argv[1] if len(sys.argv) > 1 else "tp_camera"
BANC = "banc_essai"
resultats = []


def verifier(numero, libelle, fonction):
    """Exécute une vérification et retient son résultat, sans jamais planter."""
    try:
        ok, detail = fonction()
    except NotImplementedError:
        resultats.append((numero, libelle, None, "fonction pas encore écrite"))
        return
    except Exception as erreur:
        resultats.append((numero, libelle, False,
                          "%s : %s" % (type(erreur).__name__, erreur)))
        return
    resultats.append((numero, libelle, bool(ok), detail))


def scene_de_test():
    """Fabrique une vidéo : fond fixe, puis un objet qui traverse."""
    os.makedirs(BANC, exist_ok=True)
    chemin = os.path.join(BANC, "scene.mp4")
    if os.path.isfile(chemin):
        return chemin
    sortie = cv2.VideoWriter(chemin, cv2.VideoWriter_fourcc(*"mp4v"), 10, (320, 240))
    for i in range(80):
        image = np.full((240, 320, 3), 40, np.uint8)
        if i >= 30:
            x = 20 + (i - 30) * 5
            cv2.rectangle(image, (x, 90), (x + 70, 170), (235, 235, 235), -1)
        sortie.write(image)
    sortie.release()
    return chemin


tp = importlib.import_module(MODULE)
scene = scene_de_test()


# ------------------------------------------------------------------ exercice 1
def test1():
    url = tp.construire_url_rtsp("192.168.1.50", "Admin", "secret")
    attendu = "rtsp://Admin:secret@192.168.1.50:88/videoMain"
    if url != attendu:
        return False, "obtenu %r, attendu %r" % (url, attendu)
    sous = tp.construire_url_rtsp("10.0.0.9", "u", "p", "videoSub", 88)
    if sous != "rtsp://u:p@10.0.0.9:88/videoSub":
        return False, "le flux secondaire n'est pas pris en compte : %r" % sous
    return True, url


# ------------------------------------------------------------------ exercice 2
def test2():
    capture = tp.ouvrir_flux(scene)
    ok, image = capture.read()
    capture.release()
    if not ok:
        return False, "le flux s'ouvre mais aucune image n'est lue"
    leve = False
    try:
        tp.ouvrir_flux(os.path.join(BANC, "inexistant.mp4"))
    except RuntimeError:
        leve = True
    except Exception as erreur:
        return False, "erreur inattendue sur un flux absent : %s" % type(erreur).__name__
    if not leve:
        return False, "un flux introuvable doit lever une RuntimeError"
    return True, "image de %dx%d lue" % (image.shape[1], image.shape[0])


# ------------------------------------------------------------------ exercice 3
def test3():
    capture = tp.ouvrir_flux(scene)
    fond = None
    premier = None
    mouvements = []
    for numero in range(60):
        ok, image = capture.read()
        if not ok:
            break
        mouvement, surface, fond = tp.detecter_mouvement(fond, image, 25, 800)
        if premier is None:
            premier = (mouvement, surface)
        mouvements.append(mouvement)
    capture.release()

    if premier != (False, 0):
        return False, ("sur la toute première image il n'y a pas encore de fond : "
                       "attendu (False, 0), obtenu %r" % (premier,))
    if fond is None or len(getattr(fond, "shape", ())) != 2:
        return False, "le nouveau fond doit être une image en niveaux de gris"
    calmes = mouvements[1:25]
    agites = mouvements[35:55]
    if any(calmes):
        return False, "du mouvement est détecté alors que la scène est fixe"
    if not any(agites):
        return False, "aucun mouvement détecté alors que l'objet traverse"
    return True, "%d images analysées, %d avec mouvement" % (
        len(mouvements), sum(mouvements))


# ------------------------------------------------------------------ exercice 4
def test4():
    maintenant = 1000.0
    cas = [
        # (arme, mouvement, manuel, fin_prolongation) -> attendu
        ((False, False, False, 0), False, "désarmé et rien ne bouge"),
        ((False, True, False, 0), False, "désarmé : un mouvement n'enregistre pas"),
        ((True, True, False, 0), True, "armé avec mouvement"),
        ((True, False, False, 0), False, "armé, mouvement terminé, prolongation écoulée"),
        ((True, False, False, 1005.0), True, "armé, prolongation en cours"),
        ((False, False, True, 0), True, "manuel : fonctionne même désarmé"),
        ((True, False, True, 0), True, "manuel prioritaire"),
    ]
    for arguments, attendu, description in cas:
        obtenu = tp.doit_enregistrer(*arguments, maintenant=maintenant)
        if bool(obtenu) != attendu:
            return False, "%s : attendu %s, obtenu %s" % (description, attendu, obtenu)
    return True, "les 7 situations sont correctes"


# ------------------------------------------------------------------ exercice 5
def test5():
    dossier = os.path.join(BANC, "enr")
    shutil.rmtree(dossier, ignore_errors=True)
    quand = dt.datetime(2026, 3, 14, 9, 5, 2)
    chemin = tp.nom_enregistrement(dossier, "detection", quand)
    attendu = os.path.join(dossier, "camera_20260314_090502_detection.mp4")
    if chemin != attendu:
        return False, "obtenu %r, attendu %r" % (chemin, attendu)
    if not os.path.isdir(dossier):
        return False, "le dossier doit être créé s'il n'existe pas"
    return True, os.path.basename(chemin)


# ------------------------------------------------------------------ exercice 6
def test6():
    dossier = os.path.join(BANC, "purge")
    shutil.rmtree(dossier, ignore_errors=True)
    os.makedirs(dossier)
    maintenant = time.time()
    fichiers = {"camera_vieux_detection.mp4": 30, "camera_recent_detection.mp4": 1}
    for nom, jours in fichiers.items():
        chemin = os.path.join(dossier, nom)
        open(chemin, "wb").write(b"0" * 128)
        os.utime(chemin, (maintenant - jours * 86400,) * 2)
    temoin = os.path.join(dossier, "notes.txt")
    open(temoin, "w").write("ne pas supprimer")

    supprimes = tp.purger(dossier, 7, maintenant)
    restants = set(os.listdir(dossier))

    if "camera_vieux_detection.mp4" in restants:
        return False, "le fichier de 30 jours aurait dû être supprimé"
    if "camera_recent_detection.mp4" not in restants:
        return False, "le fichier d'un jour ne devait pas être supprimé"
    if "notes.txt" not in restants:
        return False, "seuls les fichiers .mp4 doivent être supprimés"
    if list(supprimes) != ["camera_vieux_detection.mp4"]:
        return False, "la liste retournée est %r" % (supprimes,)
    if tp.purger(os.path.join(BANC, "dossier_absent"), 7) != []:
        return False, "un dossier absent doit retourner une liste vide"
    return True, "1 supprimé, 1 conservé, fichier non vidéo intact"


# ------------------------------------------------------------------ exercice 7
def test7():
    fichier = os.path.join(BANC, "journal.txt")
    if os.path.exists(fichier):
        os.remove(fichier)
    ligne1 = tp.journaliser(fichier, "armement", "essai")
    ligne2 = tp.journaliser(fichier, "purge", "3 fichiers")
    contenu = open(fichier, encoding="utf-8").read().splitlines()
    if len(contenu) != 2:
        return False, "%d ligne(s) dans le fichier au lieu de 2" % len(contenu)
    if "armement" not in ligne1 or "essai" not in ligne1:
        return False, "la ligne retournée est %r" % ligne1
    if ligne1.count("|") != 2:
        return False, "format attendu : date | evenement | detail (obtenu %r)" % ligne1
    if contenu[1] != ligne2:
        return False, "le fichier doit être complété, pas réécrit"
    return True, ligne1
# ------------------------------------------------------------------


verifier(1, "L'adresse RTSP de la Foscam est correctement construite", test1)
verifier(2, "Le flux s'ouvre, et un flux absent lève une erreur claire", test2)
verifier(3, "Le mouvement est détecté, et seulement quand il y en a", test3)
verifier(4, "La règle d'enregistrement respecte les quatre situations", test4)
verifier(5, "Le nom de l'enregistrement est correctement composé", test5)
verifier(6, "La purge supprime les anciens et épargne les autres", test6)
verifier(7, "Le journal ajoute une ligne horodatée sans écraser", test7)

largeur = 78
print("\n" + "=" * largeur)
print("TP-FOSCAM-01 — vérification des exercices".center(largeur))
print("=" * largeur)
faits = 0
for numero, libelle, ok, detail in resultats:
    marque = {True: "REUSSI ", False: "A REVOIR", None: "A FAIRE "}[ok]
    print("Exercice %d  %-8s %s" % (numero, marque, libelle))
    if detail and ok is not True:
        print("            -> %s" % detail[:64])
    if ok:
        faits += 1
print("-" * largeur)
print("%d / %d exercices validés" % (faits, len(resultats)))
if faits == len(resultats):
    print("\nTout est vert. Lancez maintenant : python3 tp_camera.py")
