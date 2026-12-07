#!/usr/bin/env bash
set -e

echo "======================================"
echo "   УСТАНОВКА СИСТЕМЫ ALABAOC В /mnt"
echo "======================================"

# 1. Ставим базовые пакеты
echo "Установка пакетов (это займет время)..."
pacstrap /mnt base linux linux-firmware intel-ucode amd-ucode sudo networkmanager \
    hyprland sddm waybar kitty thunar firefox telegram-desktop tor torsocks xray macchanger nftables \
    cryptsetup python python-pyqt6 python-pyqt6-webengine flatpak lutris wine-staging steam \
    ttf-inter ttf-roboto ttf-jetbrains-mono noto-fonts

# 2. Генерируем fstab (чтобы система знала, где корень)
genfstab -U /mnt >> /mnt/etc/fstab

# 3. Заходим в систему (chroot) и настраиваем
echo "Настройка системы..."
arch-chroot /mnt bash -c '
# Имя хоста
echo "alaba" > /etc/hostname
echo "127.0.0.1 localhost" > /etc/hosts
echo "::1 localhost" >> /etc/hosts
echo "127.0.1.1 alaba.localdomain alaba" >> /etc/hosts

# Пароли root и пользователя sam
echo "root:alaba" | chpasswd
useradd -m -G wheel -s /bin/bash sam
echo "sam:alaba" | chpasswd
echo "sam ALL=(ALL) NOPASSWD: ALL" >> /etc/sudoers

# Время и локаль
ln -sf /usr/share/zoneinfo/Europe/Moscow /etc/localtime
hwclock --systohc
echo "en_US.UTF-8 UTF-8" > /etc/locale.gen
echo "ru_RU.UTF-8 UTF-8" >> /etc/locale.gen
locale-gen
echo "LANG=ru_RU.UTF-8" > /etc/locale.conf

# --- НАСТРОЙКА LUKS В INITRAMFS ---
# Добавляем hook encrypt, чтобы при загрузке спрашивал пароль
sed -i "s/^HOOKS=.*/HOOKS=(base udev autodetect modconf block encrypt filesystems keyboard fsck)/" /etc/mkinitcpio.conf
mkinitcpio -p linux

# --- УСТАНОВКА ЗАГРУЗЧИКА (Systemd-boot) ---
bootctl --path=/boot install

# Получаем PARTUUID зашифрованного раздела
PARTUUID=$(blkid -s PARTUUID -o value $(findmnt -n -o SOURCE / | sed "s/\/dev\/mapper\/cryptroot//" | xargs blkid -s PARTUUID -o value))

# Конфиг загрузчика
cat > /boot/loader/entries/alaba.conf << EOF
title AlabaOC (Encrypted)
linux /vmlinuz-linux
initrd /initramfs-linux.img
options root=/dev/mapper/cryptroot cryptdevice=PARTUUID=$PARTUUID:cryptroot rw quiet splash loglevel=3
EOF

cat > /boot/loader/loader.conf << EOF
default alaba.conf
timeout 3
editor 0
EOF

# Включаем службы
systemctl enable NetworkManager
systemctl enable sddm
'

echo "======================================"
echo "   СИСТЕМА УСТАНОВЛЕНА!"
echo "   Выходи из chroot (команда exit) и перезагружайся."
echo "   При загрузке введи пароль: alaba"
echo "======================================"
