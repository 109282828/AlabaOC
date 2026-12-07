#!/bin/bash
set -e
echo "=== УСТАНОВКА ЗАВИСИМОСТЕЙ AlabaOC ==="

# Многопользовательские пакеты и GUI
sudo pacman -Syu --noconfirm
sudo pacman -S --noconfirm base-devel git python python-pyqt6 python-pyqt6-webengine python-pyqt6-charts \
    hyprland waybar hyprpaper sddm kitty thunar firefox \
    tor torsocks xray macchanger nftables cryptsetup \
    linux-zen zram-generator preload \
    flatpak lutris wine-staging steam gamemode mangohud \
    ttf-inter ttf-roboto ttf-jetbrains-mono noto-fonts

# Включаем Flatpak
flatpak remote-add --if-not-exists flathub https://flathub.org/repo/flathub.flatpakrepo

# Включаем SDDM
sudo systemctl enable sddm

echo "=== БАЗА УСТАНОВЛЕНА ==="
