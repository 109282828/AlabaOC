#!/bin/bash
set -e

echo "=== УСТАНОВКА ALABAOC НА KDE ==="

# 1. Копируем ярлыки
mkdir -p ~/.local/share/applications
cp airootfs/usr/local/bin/*.desktop ~/.local/share/applications/ 2>/dev/null || true
chmod +x ~/.local/share/applications/*.desktop

# 2. Копируем скрипты приложений
sudo cp airootfs/usr/local/bin/*.py /usr/local/bin/ 2>/dev/null || true
sudo chmod +x /usr/local/bin/*.py 2>/dev/null || true

# 3. Копируем обои
mkdir -p ~/Pictures/Wallpapers
cp airootfs/root/skel/.config/hypr/wallpapers/desktop.jpg ~/Pictures/Wallpapers/ 2>/dev/null || true
plasma-apply-wallpaperimage ~/Pictures/Wallpapers/desktop.jpg

# 4. Включаем темную тему и иконки
kwriteconfig6 --file kdeglobals --group Icons --key Theme "Papirus-Dark"
qdbus6 org.kde.KWin /KWin reconfigure 2>/dev/null || true

echo "=== ГОТОВО! ПРИЛОЖЕНИЯ В МЕНЮ ПУСК ==="
