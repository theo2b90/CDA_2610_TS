#!/bin/bash
# =====================================================================
# PROJ-DOCKER-01 - Sauvegarde du service (palier 5)
# v0.1 - gf
# =====================================================================
# Produit une archive contenant TOUT ce qui est necessaire a la remise
# en service sur une autre machine.
#
# Usage :  bash scripts/sauvegarde.sh
# =====================================================================
set -e
cd "$(dirname "$0")/.."
source .env

HORODATAGE=$(date +%Y%m%d-%H%M)
DOSSIER="sauvegarde-$HORODATAGE"
mkdir -p "$DOSSIER"

echo "[1/4] Export de la base de donnees..."
# Le contenu du wiki vit integralement dans PostgreSQL.
docker compose exec -T db pg_dump -U "$DB_USER" "$DB_NAME" > "$DOSSIER/base.sql"

echo "[2/4] Copie de la configuration..."
cp compose.yml .env "$DOSSIER/"

echo "[3/4] Archive du volume WireGuard..."
# Un volume nomme ne se copie pas directement : on le monte dans un
# conteneur jetable qui en produit une archive.
# Conserver les cles = les clients existants restent valables.
if docker volume inspect palier3_wg-data >/dev/null 2>&1; then
  docker run --rm \
    -v palier3_wg-data:/source:ro \
    -v "$PWD/$DOSSIER":/sortie \
    busybox tar czf /sortie/wg-data.tar.gz -C /source .
  echo "  cles WireGuard conservees : les clients existants resteront valables"
else
  echo "  volume palier3_wg-data introuvable -- rien a sauvegarder"
fi

echo "[4/4] Archivage..."
tar czf "$DOSSIER.tar.gz" "$DOSSIER"
rm -rf "$DOSSIER"

echo
echo "Sauvegarde : $DOSSIER.tar.gz"
ls -lh "$DOSSIER.tar.gz"
echo
echo "ATTENTION : une sauvegarde qui reste sur le serveur ne sert a rien."
echo "Copiez-la sur la machine B MAINTENANT."
