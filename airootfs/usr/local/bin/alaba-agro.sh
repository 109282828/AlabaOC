#!/bin/bash
echo "=== АГРО-БУСТ АКТИВИРОВАН ==="

# 1. Разгон процессора на максимум
for cpu in /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor; do
    echo performance > $cpu 2>/dev/null || true
done

# 2. Вентиляторы на 100% (Acer)
sudo modprobe acer-wmi 2>/dev/null || true
echo "100" > /sys/devices/platform/acer-wmi/hwmon/hwmon*/pwm1_enable 2>/dev/null || true

# 3. Отключаем энергосбережение и оптимизируем память
sudo sysctl -w vm.swappiness=1
sudo sysctl -w vm.vfs_cache_pressure=10
sudo sysctl -w net.core.default_qdisc=fq
sudo sysctl -w net.ipv4.tcp_congestion_control=bbr

# 4. Включаем Gamemode
if command -v gamemoded &> /dev/null; then
    gamemoded -r &
fi

echo "=== МАКСИМАЛЬНАЯ ПРОИЗВОДИТЕЛЬНОСТЬ ВКЛЮЧЕНА ==="
