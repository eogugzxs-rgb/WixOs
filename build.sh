#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
if [[ $EUID != 0 ]]; then echo 'Execute: sudo bash build.sh'; exit 1; fi
if [[ $(uname -m) != x86_64 ]]; then echo 'Use Linux x86_64.'; exit 1; fi
. /etc/os-release
if [[ ${ID:-} != debian || ${VERSION_CODENAME:-} != trixie ]]; then echo 'Use Debian 13 (trixie) nativo ou em VM, não WSL.'; exit 1; fi
if ! mountpoint -q /proc || ! (unshare -m true 2>/dev/null); then echo 'A compilação precisa de uma VM Linux completa com suporte a mounts.'; exit 1; fi
free_kb=$(df -Pk . | awk 'NR==2 {print $4}')
if (( free_kb < 25*1024*1024 )); then echo 'Libere ao menos 25 GB no disco de compilação.'; exit 1; fi
apt-get update
apt-get install -y live-build debootstrap xorriso squashfs-tools grub-pc-bin grub-efi-amd64-bin mtools dosfstools
mkdir -p build
cd build
# Rebuild in a dedicated directory, not the running system.
if [[ -d chroot || -d .build ]]; then lb clean --purge; fi
lb config --mode debian --distribution trixie --architectures amd64 \
  --binary-images iso-hybrid --bootloaders 'grub-pc grub-efi' \
  --archive-areas 'main contrib non-free non-free-firmware' \
  --debian-installer live --debian-installer-gui true \
  --bootappend-live 'boot=live components locales=pt_BR.UTF-8 keyboard-layouts=br timezone=America/Sao_Paulo hostname=wixos username=user' \
  --iso-application 'WixOs 1.0 Alpha' --iso-volume 'WIXOS_1_0_ALPHA'
cp -a ../config/. config/
lb build 2>&1 | tee build.log
if [[ ! -s live-image-amd64.hybrid.iso ]]; then echo 'ISO não encontrada; consulte build/build.log.'; exit 1; fi
mkdir -p ../dist
cp live-image-amd64.hybrid.iso ../dist/WixOs-1.0-alpha-amd64.iso
(cd ../dist && sha256sum WixOs-1.0-alpha-amd64.iso > SHA256SUMS)
echo 'ISO criada em dist/WixOs-1.0-alpha-amd64.iso'
