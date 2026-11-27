# -*- coding: utf-8 -*-
"""TP-FOSCAM-01 — Enregistreur vidéo minimal, une caméra Foscam C2M.

FICHIER DE TRAVAIL DU STAGIAIRE. Sept fonctions sont à écrire.
Chacune porte sa consigne. Lancez « python3 test_tp.py » après chacune.

    python3 tp_camera.py                  utilise config_tp.json
    python3 tp_camera.py --sans-fenetre   sans affichage, pour un poste sans écran

Sans écran, le clavier n'est pas disponible : mettez « armer_au_demarrage »
à true dans config_tp.json pour tester l'enregistrement automatique.

Une fois lancé, la fenêtre affiche le direct. Commandes au clavier :

    a   armer la surveillance          d   désarmer
    e   enregistrement manuel (bascule) p   purger maintenant
    q   quitter

Sept fonctions sont à écrire. Chacune est vérifiée par test_tp.py.
Écrivez-en une, lancez les tests, passez à la suivante.
"""

import datetime as dt
import json
import os
import sys
import time

import cv2
import numpy as np


# =============================================================== EXERCICE 1
def construire_url_rtsp(ip, utilisateur, mot_de_passe, flux="videoMain",
                        port=88):
    """Construit l'adresse RTSP d'une caméra Foscam C2M.

    La forme attendue est :

        rtsp://UTILISATEUR:MOTDEPASSE@ADRESSE:PORT/FLUX

    Attention au port : la C2M utilise le 88, et non le 554 de beaucoup
    d'autres marques. Le flux « videoMain » est la pleine définition,
    « videoSub » le flux allégé.

    >>> construire_url_rtsp("192.168.1.50", "Admin", "secret")
    'rtsp://Admin:secret@192.168.1.50:88/videoMain'
    """
    # >>> À COMPLÉTER — exercice 1 <<<
    # Construisez et retournez l'adresse. Un seul return suffit.
    raise NotImplementedError(
        "Exercice 1 : cette fonction reste à écrire.")


# =============================================================== EXERCICE 2
def ouvrir_flux(source):
    """Ouvre un flux vidéo et retourne l'objet de capture.

    `source` peut être une URL RTSP ou le chemin d'un fichier vidéo : c'est
    ce qui permet de travailler sans caméra branchée.

    La fonction doit lever une RuntimeError avec un message utile si le flux
    ne s'ouvre pas, plutôt que de retourner un objet inutilisable.
    """
    # >>> À COMPLÉTER — exercice 2 <<<
    # Ouvrez le flux, vérifiez qu'il est ouvert, retournez la capture.
    raise NotImplementedError(
        "Exercice 2 : cette fonction reste à écrire.")


# =============================================================== EXERCICE 3
def detecter_mouvement(fond, image, seuil=25, surface_min=1500):
    """Compare l'image au fond mémorisé et dit s'il y a du mouvement.

    Retourne un triplet (mouvement, surface, nouveau_fond).

    Marche à suivre :
      1. convertir l'image en niveaux de gris, puis la flouter
         (cv2.cvtColor, cv2.GaussianBlur avec un noyau de (21, 21))
      2. si `fond` vaut None, il n'y a pas encore de référence :
         retourner (False, 0, image_grise)
      3. calculer la différence absolue entre l'image grise et le fond
         (cv2.absdiff), puis la seuiller (cv2.threshold)
      4. dilater le résultat (cv2.dilate) pour reboucher les trous
      5. chercher les contours (cv2.findContours) et additionner la surface
         de ceux qui dépassent `surface_min` (cv2.contourArea)
      6. il y a mouvement si cette surface est supérieure à zéro

    Le nouveau fond retourné est simplement l'image grise courante.
    """
    # >>> À COMPLÉTER — exercice 3 <<<
    # Suivez la marche à suivre décrite au-dessus, étape par étape.
    # Retournez bien un triplet : (mouvement, surface, nouveau_fond).
    raise NotImplementedError(
        "Exercice 3 : cette fonction reste à écrire.")


# =============================================================== EXERCICE 4
def doit_enregistrer(arme, mouvement, manuel, fin_prolongation, maintenant=None):
    """Décide s'il faut écrire dans le fichier à cet instant.

    C'est la fonction la plus courte du TP et la plus importante : elle
    contient à elle seule la règle du cahier des charges.

      1. l'enregistrement manuel prime : il fonctionne même désarmé ;
      2. sinon, si la surveillance n'est pas armée, on n'enregistre pas ;
      3. armé et mouvement en cours : on enregistre ;
      4. armé, mouvement terminé : on continue tant que `maintenant` est
         inférieur à `fin_prolongation`.

    `maintenant` vaut time.time() par défaut. Le paramètre existe pour que
    les tests puissent simuler l'écoulement du temps.

    Remarquez ce que la fonction ne fait PAS : elle ne coupe jamais le direct.
    Voir l'image et enregistrer l'image sont deux choses différentes.
    """
    if maintenant is None:
        maintenant = time.time()
    # >>> À COMPLÉTER — exercice 4 <<<
    # Quatre lignes suffisent. Respectez l'ordre des règles.
    raise NotImplementedError(
        "Exercice 4 : cette fonction reste à écrire.")


# =============================================================== EXERCICE 5
def nom_enregistrement(dossier, motif="detection", horodatage=None):
    """Fabrique le chemin complet d'un nouvel enregistrement.

    Forme attendue :  DOSSIER/camera_AAAAMMJJ_HHMMSS_MOTIF.mp4

    Utilisez datetime.strftime avec le format "%Y%m%d_%H%M%S". Le paramètre
    `horodatage` sert aux tests ; s'il vaut None, prenez l'heure courante.

    Le dossier doit être créé s'il n'existe pas (os.makedirs).
    """
    if horodatage is None:
        horodatage = dt.datetime.now()
    # >>> À COMPLÉTER — exercice 5 <<<
    # Créez le dossier si besoin, puis composez le nom du fichier.
    raise NotImplementedError(
        "Exercice 5 : cette fonction reste à écrire.")


# =============================================================== EXERCICE 6
def purger(dossier, retention_jours, maintenant=None):
    """Supprime les enregistrements plus vieux que `retention_jours`.

    Retourne la liste des noms de fichiers supprimés.

    Marche à suivre :
      1. calculer la date limite : maintenant - retention_jours en secondes
         (un jour = 86400 secondes)
      2. parcourir les fichiers .mp4 du dossier (os.listdir)
      3. comparer leur date de modification (os.stat(...).st_mtime) à la
         limite, et supprimer (os.remove) ceux qui sont trop anciens

    Si le dossier n'existe pas, retournez une liste vide plutôt que de
    provoquer une erreur.
    """
    if maintenant is None:
        maintenant = time.time()
    # >>> À COMPLÉTER — exercice 6 <<<
    # Parcourez le dossier et supprimez ce qui est trop ancien.
    raise NotImplementedError(
        "Exercice 6 : cette fonction reste à écrire.")


# =============================================================== EXERCICE 7
def journaliser(fichier, evenement, detail=""):
    """Ajoute une ligne horodatée au journal, et la retourne.

    Format attendu, une ligne par événement :

        JJ/MM/AAAA HH:MM:SS | EVENEMENT | DETAIL

    Le fichier est ouvert en mode ajout ("a"), en encodage utf-8, et la
    ligne se termine par un retour à la ligne. Retournez la ligne écrite,
    sans le retour à la ligne final.
    """
    # >>> À COMPLÉTER — exercice 7 <<<
    # Composez la ligne, ajoutez-la au fichier, retournez-la.
    raise NotImplementedError(
        "Exercice 7 : cette fonction reste à écrire.")


# ==========================================================================
#  À PARTIR D'ICI, RIEN À MODIFIER
#  Le programme principal utilise vos sept fonctions. Dès qu'elles sont
#  justes, il fonctionne.
# ==========================================================================

CONFIG_DEFAUT = {
    "ip": "192.168.1.50",
    "utilisateur": "Admin",
    "mot_de_passe": "",
    "port": 88,
    "flux": "videoSub",
    "source_secours": "",
    "dossier": "enregistrements",
    "journal": "journal.txt",
    "seuil": 25,
    "surface_min": 1500,
    "secondes_apres": 5,
    "retention_jours": 7,
    "fps": 10,
    "armer_au_demarrage": False,
}


def charger_config(chemin="config_tp.json"):
    config = dict(CONFIG_DEFAUT)
    if os.path.isfile(chemin):
        with open(chemin, encoding="utf-8") as fichier:
            config.update(json.load(fichier))
    return config


def principal():
    config = charger_config()
    avec_fenetre = "--sans-fenetre" not in sys.argv

    source = config["source_secours"] or construire_url_rtsp(
        config["ip"], config["utilisateur"], config["mot_de_passe"],
        config["flux"], config["port"])
    print("Source : %s" % source)

    capture = ouvrir_flux(source)
    journaliser(config["journal"], "demarrage", source)

    fond = None
    arme = bool(config["armer_au_demarrage"])
    manuel = False
    fin_prolongation = 0.0
    ecrivain = None
    fichier_courant = ""
    derniere_purge = 0.0

    print("Commandes : a=armer  d=desarmer  e=manuel  p=purger  q=quitter")
    try:
        while True:
            ok, image = capture.read()
            if not ok:
                if config["source_secours"]:          # fichier : on reboucle
                    capture.set(cv2.CAP_PROP_POS_FRAMES, 0)
                    continue
                print("Flux interrompu.")
                break

            mouvement, surface, fond = detecter_mouvement(
                fond, image, config["seuil"], config["surface_min"])
            if mouvement:
                fin_prolongation = time.time() + config["secondes_apres"]

            if doit_enregistrer(arme, mouvement, manuel, fin_prolongation):
                if ecrivain is None:
                    motif = "manuel" if manuel else "detection"
                    fichier_courant = nom_enregistrement(config["dossier"], motif)
                    hauteur, largeur = image.shape[:2]
                    ecrivain = cv2.VideoWriter(
                        fichier_courant, cv2.VideoWriter_fourcc(*"mp4v"),
                        config["fps"], (largeur, hauteur))
                    journaliser(config["journal"], "enregistrement_debut",
                                os.path.basename(fichier_courant))
                ecrivain.write(image)
            elif ecrivain is not None:
                ecrivain.release()
                ecrivain = None
                journaliser(config["journal"], "enregistrement_fin",
                            os.path.basename(fichier_courant))

            if time.time() - derniere_purge > 300:
                derniere_purge = time.time()
                for nom in purger(config["dossier"], config["retention_jours"]):
                    journaliser(config["journal"], "purge", nom)

            if avec_fenetre:
                apercu = image.copy()
                etat = "ARMEE" if arme else "desarmee"
                couleur = (0, 0, 220) if (ecrivain is not None) else (220, 180, 0)
                cv2.putText(apercu, "%s %s %s" % (
                    etat,
                    "| mouvement" if mouvement else "",
                    "| ENREGISTRE" if ecrivain is not None else ""),
                    (12, 28), cv2.FONT_HERSHEY_SIMPLEX, 0.7, couleur, 2)
                cv2.imshow("TP-FOSCAM-01 - direct", apercu)
                touche = cv2.waitKey(1) & 0xFF
                if touche == ord("q"):
                    break
                if touche == ord("a"):
                    arme = True
                    journaliser(config["journal"], "armement", "")
                if touche == ord("d"):
                    arme = False
                    journaliser(config["journal"], "desarmement", "")
                if touche == ord("e"):
                    manuel = not manuel
                    journaliser(config["journal"], "manuel",
                                "actif" if manuel else "arrete")
                if touche == ord("p"):
                    supprimes = purger(config["dossier"], config["retention_jours"])
                    print("Purge : %d fichier(s)" % len(supprimes))
            else:
                time.sleep(1.0 / max(config["fps"], 1))
    finally:
        if ecrivain is not None:
            ecrivain.release()
        capture.release()
        if avec_fenetre:
            cv2.destroyAllWindows()
        journaliser(config["journal"], "arret", "")


if __name__ == "__main__":
    principal()
