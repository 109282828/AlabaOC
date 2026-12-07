#!/bin/bash
# /usr/local/bin/alaba-optimize

echo "=== АНАЛИЗ ЖЕЛЕЗА AlabaOC ==="

CPU_CORES=$(nproc)
RAM_TOTAL=$(free -m | awk '/^Mem:/{print $2}')

echo "Ядер CPU: $CPU_CORES | ОЗУ: ${RAM_TOTAL}MB"

if [ "$RAM_TOTAL" -lt 4096 ] || [ "$CPU_CORES" -le 2 ]; then
    echo "Режим: СЛАБОЕ ЖЕЛЕЗО (Lite Mode)"
    
    # Отключаем лишние службы
    systemctl disable --now bluetooth cups avahi-daemon 2>/dev/null || true
    
    # Настраиваем ZRAM (сжатие памяти)
    cat > /etc/systemd/zram-generator.conf <<EOF
[zram0]
zram-size = ram / 2
compression-algorithm = zstd
EOF
    
    # Отключаем тяжелые эффекты Hyprland
    mkdir -p ~/.config/hypr
    echo "decoration { blur { enabled = false } }" > ~/.config/hypr/99-lite.conf
    echo "decoration { shadow { enabled = false } }" >> ~/.config/hypr/99-lite.conf
    echo "animations { enabled = false }" >> ~/.config/hypr/99-lite.conf
else
    echo "Режим: МОЩНОЕ ЖЕЛЕЗО (Pro Mode)"
    rm -f ~/.config/hypr/99-lite.conf
fi

# Ставим лимиты для системы
echo "vm.swappiness = 10" > /etc/sysctl.d/99-alaba.conf
echo "vm.vfs_cache_pressure = 50" >> /etc/sysctl.d/99-alaba.conf
sysctl -p /etc/sysctl.d/99-alaba.conf
