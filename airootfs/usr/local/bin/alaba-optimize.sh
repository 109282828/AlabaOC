#!/bin/bash
# /usr/local/bin/alaba-optimize.sh

CPU_CORES=$(nproc)
RAM_TOTAL=$(free -m | awk '/^Mem:/{print $2}')

if [ "$RAM_TOTAL" -lt 4096 ] || [ "$CPU_CORES" -le 2 ]; then
    # Слабое железо
    echo "Режим: Lite"
    systemctl disable --now bluetooth cups avahi-daemon 2>/dev/null || true
    cat > /etc/systemd/zram-generator.conf <<EOF
[zram0]
zram-size = ram / 2
compression-algorithm = zstd
EOF
    # Отключаем тяжелые эффекты
    mkdir -p /home/sam/.config/hypr
    echo "decoration { blur { enabled = false } }" >> /home/sam/.config/hypr/99-lite.conf
    echo "decoration { shadow { enabled = false } }" >> /home/sam/.config/hypr/99-lite.conf
    echo "animations { enabled = false }" >> /home/sam/.config/hypr/99-lite.conf
else
    # Мощное железо
    echo "Режим: Pro"
    rm -f /home/sam/.config/hypr/99-lite.conf
fi
