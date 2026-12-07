#!/usr/bin/env bash
set -e

echo "======================================"
echo "   ШИФРОВАНИЕ ДИСКА ALABAOC (LUKS)"
echo "======================================"

# Ищем основной диск для шифрования (если не указан вручную)
DISK=$(lsblk -dpno NAME | grep -E "/dev/(sd|nvme|vd)" | head -n 1)
if [ -z "$DISK" ]; then
    echo "ОШИБКА: Диск не найден!"
    exit 1
fi

echo "Выбран диск: $DISK"
echo "ВНИМАНИЕ: Все данные на диске будут уничтожены и зашифрованы!"
read -p "Введите 'YES' для продолжения: " confirm
if [ "$confirm" != "YES" ]; then
    echo "Отмена."
    exit 1
fi

# 1. Затираем старую таблицу разделов (на всякий случай)
wipefs -a "$DISK"

# 2. Разметка диска (GPT, 512MB для EFI, остальное под LUKS)
echo "Разметка диска..."
parted -s "$DISK" mklabel gpt
parted -s "$DISK" mkpart primary fat32 1MiB 512MiB
parted -s "$DISK" set 1 esp on
parted -s "$DISK" mkpart primary ext4 512MiB 100%

mkfs.fat -F32 "${DISK}1"

# 3. Шифрование (LUKS2)
echo "Создание LUKS-контейнера (пароль по умолчанию: alaba)"
echo -n "alaba" | cryptsetup luksFormat --type luks2 --cipher aes-xts-plain64 --key-size 512 --hash sha512 "${DISK}2"

# 4. Открываем и форматируем
echo -n "alaba" | cryptsetup open "${DISK}2" cryptroot
mkfs.ext4 -F /dev/mapper/cryptroot

# 5. Монтируем (если вдруг нужно сразу ставить систему)
mkdir -p /mnt
mount /dev/mapper/cryptroot /mnt
mkdir -p /mnt/boot
mount "${DISK}1" /mnt/boot

echo "======================================"
echo "   ДИСК УСПЕШНО ЗАШИФРОВАН!"
echo "   Точка монтирования: /mnt"
echo "   Пароль для разблокировки: alaba"
echo "======================================"
