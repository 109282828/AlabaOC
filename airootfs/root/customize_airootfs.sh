#!/usr/bin/env bash
set -e -u

# Создание пользователя
useradd -m -G wheel -s /bin/bash sam
echo "sam:alaba" | chpasswd
echo "root:alaba" | chpasswd
echo "sam ALL=(ALL) NOPASSWD: ALL" >> /etc/sudoers

# Копирование конфигов
if [ -d "/root/skel" ]; then
    cp -r /root/skel/.config /home/sam/
    chown -R sam:sam /home/sam/.config
fi

# Копирование обоев
mkdir -p /usr/share/alaba/wallpapers
cp /root/skel/.config/hypr/wallpapers/*.jpg /usr/share/alaba/wallpapers/ 2>/dev/null || true

# Включение служб
systemctl enable NetworkManager
systemctl enable sddm
