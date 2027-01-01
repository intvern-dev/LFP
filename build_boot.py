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

subprocess.run(["curl", "-f", "-z", f"./cache/alpine-rootfs-{arch}.tar.gz", "-o", f"cache/alpine-rootfs-{arch}.tar.gz", f"https://dl-cdn.alpinelinux.org/alpine/v3.25/releases/{arch}/alpine-minirootfs-3.25.1-{arch}.tar.gz"], check=True)
subprocess.run(["sudo", "tar", "-xpzf", f"cache/alpine-rootfs-{arch}.tar.gz", "-C", f"./rootfs/{arch}"], check=True)

print("Where your screen? (like: /dev/fb0)")
screen = input("Screen: ")

print("Where your touchscreen? (like: /dev/input/event1)")
touch = input("Touchscreen: ")

print("Where your power button? (like: /dev/input/event0)")
button = input("Power Button: ")

print("What's your stock android?")
android = input("Android: ")

print("Where your boot.img? (like: /home/intvern-dev/nokia_3/boot.img)")
image = input("Boot image: ")

c_arch = subprocess.run(["uname", "-m"], stdout=subprocess.PIPE)
c_arch = c_arch.stdout.decode('utf-8').strip()

if not os.path.exists("cache/magiskboot"):
    subprocess.run([f"curl -L -o cache/magiskboot https://github.com/Uevo001/magiskboot-linux/raw/refs/heads/main/{c_arch}/magiskboot"], shell=True, check=True)

subprocess.run(["chmod", "+x", "cache/magiskboot"], check=True)
subprocess.run(["cache/magiskboot", "unpack", f"{image}"], check=True)

if not os.path.exists("cache/init"):
    subprocess.run(["curl -L -o cache/init https://github.com/intvern-dev/LFP/raw/refs/heads/main/init"], shell=True, check=True)


if not os.path.exists("cache/install.sh"):
    subprocess.run(["curl -L -o cache/install.sh https://github.com/intvern-dev/LFP/raw/refs/heads/main/install.sh"], shell=True, check=True)

if not os.path.exists("cache/patch.sh"):
    subprocess.run(["curl -L -o cache/install.sh https://github.com/intvern-dev/LFP/raw/refs/heads/main/install.sh"], shell=True, check=True)


subprocess.run([f"sudo cp cache/patch.sh rootfs/{arch}"], shell=True, check=True)
subprocess.run([f"sudo chmod +x rootfs/{arch}/patch.sh"], shell=True, check=True)

subprocess.run([f"sudo cp cache/install.sh rootfs/{arch}"], shell=True, check=True)
subprocess.run([f"sudo chmod +x rootfs/{arch}/install.sh"], shell=True, check=True)

subprocess.run([f"printf 'screen={screen}\ntouch={touch}\nbutton={button}\nandroid={android}' | sudo tee rootfs/{arch}/etc/lfp.conf > /dev/null"], shell=True, check=True)
subprocess.run([f"echo 'nameserver 8.8.8.8' | sudo tee rootfs/{arch}/etc/resolv.conf > /dev/null"], shell=True, check=True)

subprocess.run([f"curl -L -o cache/apk-tool.apk https://dl-cdn.alpinelinux.org/alpine/v3.25/main/{c_arch}/apk-tools-static-3.0.15-r0.apk && tar -xpzf cache/apk-tool.apk -C cache/"], shell=True, check=True)
subprocess.run([f"sudo cache/sbin/apk.static -X https://dl-cdn.alpinelinux.org/alpine/v3.25/main/ -X https://dl-cdn.alpinelinux.org/alpine/v3.25/community/ -U --allow-untrusted --root rootfs/{arch} --arch {arch} add --no-cache dropbear dialog"], shell=True, check=True)

subprocess.run(["sudo rm -f ramdisk.cpio"], shell=True, check=True)
subprocess.run([f"sudo sh -c 'cd rootfs/{arch} && find . | cpio -o -H newc' > ramdisk.cpio"], shell=True, check=True)

subprocess.run([f"cache/magiskboot repack {image} LFP.img"], shell=True, check=True)
subprocess.run(["sudo sh clear.sh"], shell=True, check=True)

print("Success! Now you need flash LFP.img to boot")
