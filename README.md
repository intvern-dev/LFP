# LFP
LFP (Linux for phone) is a project that do linux on android phones.
Not vibecoded!

# What need to create boot.img
To build LFP you need:
Root
Termux/ADB
Unlocked bootloader
Linux on pc.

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

Next question: Where your boot.img?
You need find it or dump.
Now type full path, mine is /home/intvern-dev/boot.img

# Installation
First you need enternet. I did only RNDIS now.
Do this command

``` Bash
sudo ip link show
```

Now connect your flashed phone and type this command

``` Bash
sudo ip link show
```

You can find new device. Copy name of this device, mine is `enp0s26u1u4`
Now type:

``` Bash
sudo ip addr add 192.168.137.1/24 dev {name}
sudo ip link set {name} up
```
Now you can connect:
``` Bash
ssh root@192.168.137.2
```
Password is `lfp`, i recommend set another password by changing it in `init`.

Also you can use `connect.sh`
``` Bash
sh connect.sh
```

For test you can type:
``` Bash
cat /dev/urandom > /dev/graphics/fb0
```

sudo sysctl -w net.ipv4.ip_forward=1

sudo firewall-cmd --zone=FedoraWorkstation --add-masquerade
sudo firewall-cmd --zone=trusted --add-interface={name}

# Tested on
On pc i have fedora. Phone is Nokia 3 and i can say i works good!
