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

# 5. ЖЕСТКАЯ УСТАНОВКА ОБОЕВ (чтобы не слетали)
kwriteconfig6 --file plasma-org.kde.plasma.desktop-appletsrc --group Containments --group 1 --group Wallpaper --group org.kde.image --group General --key Image "file:///home/sam/Pictures/Wallpapers/desktop.jpg" 2>/dev/null || true

# 6. Включаем темную тему и иконки
kwriteconfig6 --file kdeglobals --group Icons --key Theme "Papirus-Dark" 2>/dev/null || true
plasma-apply-colorscheme BreezeDark 2>/dev/null || true

# 7. Автозапуск обоев при входе (на всякий случай)
mkdir -p ~/.config/autostart
cp airootfs/root/skel/.config/autostart/alaba-wallpaper.desktop ~/.config/autostart/ 2>/dev/null || true

# 8. Перезапускаем KDE, чтобы всё применилось
qdbus6 org.kde.KWin /KWin reconfigure 2>/dev/null || true

echo "=== ГОТОВО! ВСЕ ПРИЛОЖЕНИЯ И ОБОИ НА МЕСТЕ ==="
