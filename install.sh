#!/bin/bash
set -e

echo "=== УСТАНОВКА ALABAOC НА KDE ==="

# 1. Копируем скрипты приложений в систему
sudo cp airootfs/usr/local/bin/*.py /usr/local/bin/ 2>/dev/null || true
sudo chmod +x /usr/local/bin/*.py 2>/dev/null || true
sudo cp airootfs/usr/local/bin/*.sh /usr/local/bin/ 2>/dev/null || true
sudo chmod +x /usr/local/bin/*.sh 2>/dev/null || true

# 2. Копируем ярлыки в меню Пуск
mkdir -p ~/.local/share/applications
cp airootfs/usr/local/bin/*.desktop ~/.local/share/applications/ 2>/dev/null || true
cp airootfs/usr/local/share/applications/*.desktop ~/.local/share/applications/ 2>/dev/null || true
chmod +x ~/.local/share/applications/*.desktop 2>/dev/null || true

# 3. Копируем ярлыки на Рабочий стол
mkdir -p ~/Desktop
cp airootfs/usr/local/bin/*.desktop ~/Desktop/ 2>/dev/null || true
cp airootfs/usr/local/share/applications/*.desktop ~/Desktop/ 2>/dev/null || true
chmod +x ~/Desktop/*.desktop 2>/dev/null || true

# 4. Копируем обои
mkdir -p ~/Pictures/Wallpapers
cp airootfs/root/skel/.config/hypr/wallpapers/desktop.jpg ~/Pictures/Wallpapers/ 2>/dev/null || true
plasma-apply-wallpaperimage ~/Pictures/Wallpapers/desktop.jpg 2>/dev/null || true

# 5. Включаем темную тему и иконки
kwriteconfig6 --file kdeglobals --group Icons --key Theme "Papirus-Dark" 2>/dev/null || true

# 6. Автозапуск обоев при входе
mkdir -p ~/.config/autostart
cp airootfs/root/skel/.config/autostart/alaba-wallpaper.desktop ~/.config/autostart/ 2>/dev/null || true

echo "=== ГОТОВО! ПРИЛОЖЕНИЯ В МЕНЮ И НА РАБОЧЕМ СТОЛЕ ==="
