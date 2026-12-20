# LFP
LFP (Linux for phone) is a project that do linux on android phones.
Not vibecoded!

# What need to create boot.img
To build LFP you need:
Root
Termux/ADB
Unlocked bootloader
Linux on pc.

# Depencies
You need download 
qemu-{phone-arch}-static
for debian/ubuntu:
sudo apt install qemu-{phone-arch}-static
for fedora:
sudo dnf install qemu-{phone-arch}-static



# How do it

``` Start
python build.py
```

First question:
Architecture. If you dont know open ADB/Termux and type:
``` ADB/Termux
uname -m
```
Next question:
Where your screen? It need for output. 
You need find it:
```Root-terminal
ls /dev/fb0
ls /dev/graphics/fb0
ls /dev/dri/card0
```
If one command give you directory type it in console.

Next question:
Where your power button.
To find it type in console:
``` Root-terminal
getevent -l eventX
```
Change X to 0 or 1 or 2.... Then try press the power button. If notings changes on console type another number.
For my phone:
event0 its volume buttons and power button!
event1 idk
event2 its touchscreen
event3 idk
event4 idk
event5 idk
event6 is F11 and F12
