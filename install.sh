#!/bin/bash
set -e

echo "=== УСТАНОВКА AlabaOC ==="

# 1. Пакеты
sudo pacman -Syu --noconfirm
sudo pacman -S --noconfirm python python-pyqt6 python-pyqt6-webengine waybar hyprpaper kitty sddm thunar firefox telegram-desktop tor torsocks macchanger nftables cryptsetup flatpak lutris wine-staging ttf-inter ttf-roboto ttf-jetbrains-mono noto-fonts

# 2. Папки
mkdir -p ~/.config/hypr ~/.config/waybar /usr/local/bin /usr/share/alaba

# 3. Копируем конфиги из репозитория
cp configs/hyprland.conf ~/.config/hypr/hyprland.conf
cp configs/waybar-config ~/.config/waybar/config
cp configs/waybar-style.css ~/.config/waybar/style.css

# 4. Копируем скрипты
sudo cp scripts/alaba-optimize.sh /usr/local/bin/
sudo cp scripts/alaba-anon.sh /usr/local/bin/
sudo cp scripts/alaba-crypt.sh /usr/local/bin/

# 5. Права
sudo chmod +x /usr/local/bin/alaba-*

# 6. Автозапуск
echo "exec-once = /usr/local/bin/alaba-anon.sh" >> ~/.config/hypr/hyprland.conf
echo "exec-once = /usr/local/bin/alaba-optimize.sh" >> ~/.config/hypr/hyprland.conf

echo "=== ГОТОВО! ПЕРЕЗАПУСКАЙ HYPRLAND ==="
