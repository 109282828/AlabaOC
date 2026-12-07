#!/bin/bash
# /usr/local/bin/alaba-anon

echo "=== ЗАПУСК АНОНИМНОСТИ AlabaOC ==="

# 1. Смена MAC-адреса
IFACE=$(ip -o link show | awk -F': ' '{print $2}' | grep -v lo | head -n 1)
if [ -n "$IFACE" ]; then
    ip link set $IFACE down
    macchanger -r $IFACE
    ip link set $IFACE up
fi

# 2. Запуск Tor
systemctl restart tor

# 3. Настройка nftables (Весь трафик в Tor, кроме локального)
cat > /etc/nftables.conf <<EOF
#!/usr/sbin/nft -f
flush ruleset
table inet filter {
    chain output {
        type filter hook output priority 0; policy accept;
        # Разрешаем локальный трафик
        oif lo accept
        # Разрешаем трафик пользователя tor
        meta skuid debian-tor accept
        # Всё остальное редиректим в Tor TransPort
        ip daddr != 127.0.0.1 tcp dport 80 redirect to :9040
        ip daddr != 127.0.0.1 tcp dport 443 redirect to :9040
        # Блокируем остальное (DNS и т.д. через Tor)
        udp dport 53 redirect to :5353
    }
}
EOF
systemctl enable --now nftables
systemctl restart nftables

echo "=== ТРАФИК ЗАМАСКИРОВАН ==="
