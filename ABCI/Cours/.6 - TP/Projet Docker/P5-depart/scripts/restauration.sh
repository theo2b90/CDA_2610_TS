#!/bin/bash
# =====================================================================
# PROJ-DOCKER-01 - Remise en service sur une autre machine (palier 5)
# v0.1 - gf
# =====================================================================
# Usage :  bash restauration.sh sauvegarde-AAAAMMJJ-HHMM.tar.gz
# =====================================================================
set -e
[ -z "$1" ] && { echo "Usage : bash restauration.sh <archive.tar.gz>"; exit 1; }

echo "[1/5] Extraction..."
tar xzf "$1"
DOSSIER=$(basename "$1" .tar.gz)
cp "$DOSSIER/compose.yml" "$DOSSIER/.env" .

echo "[2/5] Demarrage de la base seule..."
docker compose up -d db
source .env

echo "[3/5] Attente que la base soit prete..."
until docker compose exec -T db pg_isready -U "$DB_USER" -d "$DB_NAME" >/dev/null 2>&1; do
  sleep 2
done

echo "[4/5] Import des donnees..."
docker compose exec -T db psql -U "$DB_USER" -d "$DB_NAME" < "$DOSSIER/base.sql"

echo "[5/5] Demarrage du service complet..."
docker compose up -d

echo
echo "Service remonte. Points a verifier AVANT de declarer la fin :"
echo "  - les pages du wiki sont-elles la ?"
echo "  - WG_HOST pointe-t-il toujours vers la bonne adresse ?"
echo "  - la redirection du N300 vise-t-elle la NOUVELLE machine ?"
