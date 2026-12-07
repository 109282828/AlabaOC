#!/bin/bash
# /usr/local/bin/alaba-session.sh

MAIN_PASS="100NsczxX"
PANIC_PASS="100NsczxX?!"

read -s -p "Введите пароль: " USER_PASS
echo ""

if [ "$USER_PASS" == "$PANIC_PASS" ]; then
    echo "Активация скрытого режима..."
    # Оставляем только "Мой компьютер" и "Корзину"
    rm -f /home/sam/Desktop/*.desktop
    cp /usr/share/applications/pcmanfm.desktop /home/sam/Desktop/ 2>/dev/null || true
    cp /usr/share/applications/alaba-trash.desktop /home/sam/Desktop/ 2>/dev/null || true
    exec Hyprland
    
elif [ "$USER_PASS" == "$MAIN_PASS" ]; then
    echo "Загрузка AlabaOC..."
    # Восстанавливаем все ярлыки
    cp /usr/share/alaba/desktop/*.desktop /home/sam/Desktop/ 2>/dev/null || true
    exec Hyprland
    
else
    echo "ВАС ЗАМЕТИЛИ"
    sleep 5
    reboot
fi
