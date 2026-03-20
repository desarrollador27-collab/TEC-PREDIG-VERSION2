#!/bin/bash
# Script para copiar automáticamente los DIP generados a /mnt/dip_shared
# Modifica ORIGEN si tu carpeta de DIP cambia
ORIGEN="/ruta/donde/se/generan/los/DIP"  # <-- Cambia esta ruta si es necesario
DESTINO="/mnt/dip_shared"

# Crear destino si no existe
if [ ! -d "$DESTINO" ]; then
    sudo mkdir -p "$DESTINO"
fi

# Copiar nuevos DIP (archivos y carpetas)
sudo rsync -av --ignore-existing "$ORIGEN/" "$DESTINO/"

# Mostrar estado
ls -lh "$DESTINO"
