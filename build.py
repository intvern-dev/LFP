import subprocess
from pathlib import Path
import os

Path("cache").mkdir(parents=True, exist_ok=True)
Path("rootfs").mkdir(parents=True, exist_ok=True)

a_arch = ["aarch64", "armhf", "armv7", "loongarch64", "ppc64le", "riscv64", "s390x", "x86_64", "x86"]

print("Choose architecture.")
print("Available architecture (9): aarch64, armhf, armv7, loongarch64, ppc64le, riscv64, s390x, x86_64, x86.")
arch = input("Architecture: ")

while arch not in a_arch:
    print("Unknown architecture")
    arch = input("Architecture: ")
Path(f"rootfs/{arch}").mkdir(parents=True, exist_ok=True)

subprocess.run(["curl", "-z", f"./cache/alpine-rootfs-{arch}.tar.gz", "-o", f"cache/alpine-rootfs-{arch}.tar.gz", f"https://dl-cdn.alpinelinux.org/alpine/v3.25/releases/{arch}/alpine-minirootfs-3.25.1-{arch}.tar.gz"])
subprocess.run(["sudo", "tar", "-xpzf", f"cache/alpine-rootfs-{arch}.tar.gz", "-C", f"./rootfs/{arch}"])

print("Where your screen? (like: /dev/fb0)")
screen = input("Screen: ")

print("Where your touchscreen? (like: /dev/input/event1)")
touch = input("Touchscreen: ")

print("Where your power button? (like: /dev/input/event0)")
button = input("Power Button: ")

print("Where your boot.img? (like: /home/intvern-dev/nokia_3/boot.img)")
image = input("Boot image: ")

c_arch = subprocess.run(["uname", "-m"], stdout=subprocess.PIPE)
c_arch = c_arch.stdout.decode('utf-8').strip()

if not os.path.exists("cache/magiskboot"):
    subprocess.run(["curl", "-L", "-o", "cache/magiskboot", f"https://github.com/Uevo001/magiskboot-linux/raw/refs/heads/main/{c_arch}/magiskboot"])

subprocess.run(["chmod", "+x", "cache/magiskboot"])
subprocess.run(["cache/magiskboot", "unpack", f"{image}"])

if not os.path.exists("cache/init"):
    subprocess.run(["curl", "-L", "-o", "cache/init", f"https://github.com/intvern-dev/LFP/raw/refs/heads/main/init"])

subprocess.run(["sudo", "cp", "cache/init", f"rootfs/{arch}"])
subprocess.run(["sudo", "touch", f"rootfs/{arch}/etc/lfp.conf"])
subprocess.run(["echo", "screen={screen}"])
subprocess.run(["echo", "touch={touch}"])
subprocess.run(["echo", "button={button}"])
subprocess.run(["echo nameserver 8.8.8.8 > rootfs/etc/resolv.conf"], shell=True, check=True)
subprocess.run(["sudo", "sh", "-c", f"find rootfs/{arch} | cpio -o -H newc > cache/ramdisk.cpio"])
subprocess.run(["magiskboot", "repack", f"{image}", "LFP.img"])
subprocess.run(["sudo", "sh", "clear.sh"])
print("Success! Now you need flash LFP.img to boot")
