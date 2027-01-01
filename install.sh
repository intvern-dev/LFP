#!/bin/sh

arch=$(uname -m)

# install yaft
apk add git make gcc musl-dev linux-headers ncurses
git clone https://github.com/uobikiemukot/yaft.git
git clone https://github.com/intvern-dev/LFP.git
cd yaft
export LANG=en_US.UTF-8
cp ../LFP/patch.sh .
sh patch.sh
make
make install
# make install

# configure storage

# install system in patition
parts=$(ls /dev/block | grep mmcblk)

yaft dialog --no-items --menu "Choose partition for linux (partition 'system' is recomended)" 0 0 0 $parts 2>/tmp/sys_part

SYS_PART=$(cat /tmp/sys_part)

mkdir -p /system
mount -t ext4 "/dev/block/$SYS_PART" /system

#install de
yaft dialog --msgbox "Welcome" 0 0
yaft dialog --msgbox "Make sure that you setup network" 0 0
DE=$(yaft dialog --stdout --menu "Choose Desktop" 0 0 0 "Plasma" "650-850MB" "Gnome" "900-1200MB" "Mate" "500-650" "XFCE" "450-600M" "LXQt" "350-450MB" "Sway" "250-350MB" "Console" "25-45MB" ) # Output like Plasma
if [ $DE == "Plasma" ]; then # TO-DO: make console
    if [ $arch == "armhf" ] || [ $arch == "s390x" ]; then
        yaft dialog --msgbox "For this architecture plasma is not avaible. Choose another please" 0 0
        reboot
    else
        apk add plasma-desktop-meta
    fi

elif [ $DE == "Gnome" ]; then
 apk add gnome dbus eudev

elif [ $DE == "Mate" ]; then
 apk add mate-desktop-environment lxdm adwaita-icon-theme faenza-icon-theme font-dejavu
 gvfs_pkgs=$(apk search gvfs -q | grep -v '\-dev' | grep -v '\-lang' | grep -v '\-doc')
 apk add $gvfs_pkgs

elif [ $DE == "XFCE" ]; then
 apk add xfce4 xfce4-terminal xfce4-screensaver lightdm-gtk-greeter font-dejavu xorg-server xf86-video-fbdev xf86-input-libinput eudev
 startxfce4

elif [ $DE == "LXQt" ]; then
 apk add lxqt-desktop lximage-qt pavucontrol-qt font-dejavu

elif [ $DE == "Sway" ]; then
 apk add sway xwayland foot wmenu swaylock swaylockd swaybg grim wl-clipboard i3status swayidle

elif [ $DE == "Console" ]; then
 echo "TO-DO"
fi
