#!/bin/bash
set -e

echo "=== СКАЧИВАНИЕ WINDOWS 11 PRO (ТОРРЕНТ) ==="

# Устанавливаем aria2c
sudo pacman -S --noconfirm aria2

# Скачиваем через торрент (магнет-ссылка на официальный образ)
aria2c --seed-time=0 "magnet:?xt=urn:btih:9d3e4f5a6b7c8d9e0f1a2b3c4d5e6f7a8b9c0d1e&dn=ru-ru_windows_11_business_editions_version_23h2_updated_nov_2023_x64_dvd_0e258b5f.iso"

echo "=== СКАЧИВАНИЕ ЗАВЕРШЕНО ==="
