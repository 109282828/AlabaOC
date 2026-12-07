#!/usr/bin/env bash
# shellcheck disable=SC2034

iso_name="AlabaOC"
iso_label="ALABA_OC"
iso_publisher="Alaba"
iso_application="AlabaOC Live/Install Medium"
iso_version="$(date +%Y.%m.%d)"
install_dir="arch"
buildmodes=('iso')
bootmodes=('bios.syslinux' 'uefi.systemd-boot')
arch="x86_64"
pacman_conf="pacman.conf"
airootfs_image_type="squashfs"
airootfs_image_tool_options=('-comp' 'zstd')
file_permissions=(
  ["/etc/shadow"]="0:0:400"
  ["/etc/gshadow"]="0:0:400"
  ["/root"]="0:0:750"
  ["/usr/local/bin/alaba-install"]="0:0:755"
)
