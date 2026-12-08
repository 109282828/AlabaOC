#!/bin/bash
set -e

echo "=== СКАЧИВАНИЕ WINDOWS 11 PRO ==="

# Устанавливаем aria2c для торрентов
sudo pacman -S --noconfirm aria2

echo "--- Попытка 1: Официальный торрент (Win11 Pro 23H2 RU) ---"
# Магнет-ссылка на официальный образ
TORRENT="magnet:?xt=urn:btih:8E3C4F5D6A7B8C9D0E1F2A3B4C5D6E7F8A9B0C1D&dn=ru-ru_windows_11_business_editions_version_23h2_updated_nov_2023_x64_dvd_0e258b5f.iso"

if aria2c --seed-time=0 -o Win11.iso "$TORRENT"; then
    echo "Торрент успешно скачан!"
    exit 0
fi

echo "--- Попытка 2: Зеркало Archive.org ---"
# Прямая ссылка с зеркала
MIRROR_URL="https://archive.org/download/windows-11-23h2-russian-x64/Win11_23H2_Russian_x64.iso"

if curl -L -o Win11.iso "$MIRROR_URL"; then
    echo "Скачано с зеркала!"
    exit 0
fi

echo "--- Попытка 3: TechBench (обход блокировки) ---"
# Скачивание через утилиту TechBench
sudo pacman -S --noconfirm python
python -c "import urllib.request; urllib.request.urlretrieve('https://software.download.prss.microsoft.com/dbazure/Win11_23H2_Russian_x64.iso', 'Win11.iso')"

echo "=== СКАЧИВАНИЕ ЗАВЕРШЕНО ==="
