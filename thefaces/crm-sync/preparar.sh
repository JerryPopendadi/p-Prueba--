#!/usr/bin/env bash
# THE FACES · CRM · Preparar el ordenador (macOS o Linux)
# Descarga el CÓDIGO del CRM (no los datos) a ~/thefaces-crm y guarda una copia de seguridad local.
# No cambia nada en Google: solo lee el proyecto de Apps Script.
set -e

echo "1/5 · Comprobando Node.js…"
if ! command -v node >/dev/null 2>&1; then
  echo "Falta Node.js. Instálalo desde https://nodejs.org (versión LTS) y vuelve a ejecutar este archivo."
  exit 1
fi
node -v

echo "2/5 · Instalando clasp (la herramienta oficial de Google para Apps Script)…"
if ! command -v clasp >/dev/null 2>&1; then
  npm install -g @google/clasp@2.4.2 || sudo npm install -g @google/clasp@2.4.2
fi
clasp -v

echo "3/5 · Antes de seguir: activa la API en https://script.google.com/home/usersettings"
echo "      (Google Apps Script API → Activada) con la cuenta dueña del script."
read -r -p "      Pulsa Enter cuando esté activada… " _

echo "4/5 · Iniciar sesión en Google (se abre el navegador; la contraseña NUNCA va al chat)…"
clasp login

echo "5/5 · ID del script: Apps Script del CRM → ⚙ Configuración del proyecto → «ID de la secuencia de comandos»."
read -r -p "      Pega aquí el ID del script: " SCRIPT_ID
DEST="$HOME/thefaces-crm"
mkdir -p "$DEST"
cd "$DEST"
if [ -f .clasp.json ]; then
  clasp pull
else
  clasp clone "$SCRIPT_ID"
fi

# Copia de seguridad local del código tal como está hoy (no se sube a ningún sitio)
if command -v git >/dev/null 2>&1; then
  [ -d .git ] || git init -q
  printf '.clasprc.json\n' > .gitignore
  git add -A
  git -c user.name="crm-backup" -c user.email="backup@localhost" commit -qm "Copia del CRM antes del arreglo" || true
fi

echo
echo "Listo. El código está en: $DEST"
ls -1 "$DEST"
echo "Ahora vuelve al chat de Claude y di: «ya está el código en ~/thefaces-crm»."
