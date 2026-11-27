#!/bin/bash
# =====================================================================
# PROJ-DOCKER-01 - Kit de reprise : etat de depart du PALIER 2
# Correspond a l'etat attendu en fin de palier 1.
# v0.1 - gf
# =====================================================================
#
# A UTILISER SI votre palier 1 n'aboutit pas.
# Vous devrez expliquer a l'oral pourquoi vous avez repris ce kit.
#
# Ce que ce script produit : un serveur web qui tourne, sans que rien
# n'ait ete installe sur la machine. RIEN DE PLUS.
#   - pas de persistance  -> objectif du palier 2
#   - pas de redemarrage automatique -> objectif du palier 2
#
# Lancement :  bash p1-final.sh
# =====================================================================

set -e

echo "[1/3] Suppression d'une eventuelle instance precedente..."
docker rm -f web 2>/dev/null || true

echo "[2/3] Demarrage du conteneur..."
# -d       : en arriere-plan
# -p 8080:3000 -> ici 8080:80 : GAUCHE = port de la MACHINE
#                               DROITE = port DANS le conteneur
# --name   : nom lisible, sinon Docker en invente un
docker run -d -p 8080:80 --name web nginx:1.27

echo "[3/3] Etat :"
docker ps --filter "name=web" --format "table {{.Names}}\t{{.Image}}\t{{.Status}}\t{{.Ports}}"

echo
echo "Testez : http://localhost:8080"
echo
echo "QUESTION DE REPRISE (a traiter avant d'attaquer le palier 2) :"
echo "  Modifiez la page d'accueil DANS le conteneur, puis executez"
echo "  'docker rm -f web' et relancez ce script."
echo "  Que reste-t-il de votre modification ? Pourquoi ?"
