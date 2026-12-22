#!/bin/sh

# install yaft
apk add git make gcc musl-dev linux-headers ncurses
git clone https://github.com/uobikiemukot/yaft.git
cd yaft
export LANG=en_US.UTF-8
make
make install
# test yaft
yaft dialog --yesno "Welcome" 9 32

