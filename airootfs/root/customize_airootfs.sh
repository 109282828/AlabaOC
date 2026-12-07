#!/usr/bin/env bash
set -e -u

# Пользователь
useradd -m -G wheel -s /bin/bash sam
echo "sam:alaba" | chpasswd
echo "root:alaba" | chpasswd
echo "sam ALL=(ALL) NOPASSWD: ALL" >> /etc/sudoers

# Копируем конфиги из skel
if [ -d "/root/skel" ]; then
    cp -r /root/skel/.config /home/sam/
    chown -R sam:sam /home/sam/.config
fi

# Включаем службы
systemctl enable NetworkManager
systemctl enable sddm
