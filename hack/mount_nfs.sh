#!/bin/bash

# Script para transferir DIP desde este servidor a AtoM
# Configuración
LOCAL_DIP_PATH="/mnt/dip_shared"
DEST_USER="preservacionfdpa"           # Cambia por el usuario de AtoM
DEST_HOST="192.168.10.127"         # IP del servidor AtoM
DEST_PATH="/mnt/shared_dip_preservation"

# Validar que el directorio de origen existe
if [ ! -d "$LOCAL_DIP_PATH" ]; then
    echo "Error: El directorio de origen $LOCAL_DIP_PATH no existe."
    exit 1
fi

echo "Transfiriendo archivos de $LOCAL_DIP_PATH a ${DEST_USER}@${DEST_HOST}:$DEST_PATH ..."
rsync -avz --progress "$LOCAL_DIP_PATH/" "${DEST_USER}@${DEST_HOST}:${DEST_PATH}/"
if [ $? -eq 0 ]; then
    echo "Transferencia completada correctamente."
else
    echo "Error durante la transferencia con rsync."
    exit 2
fi
