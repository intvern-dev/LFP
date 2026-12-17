import subprocess
from pathlib import Path

Path("cache").mkdir(parents=True, exist_ok=True)

def s_arch():

    print("Choose architecture.")
    print("Available architecture (9): aarch64, armhf, armv7, loongarch64, ppc64le, riscv64, s390x, x86_64, x86.")

    arch = input("Architecture: ")

    if arch == "aarch64":
        subprocess.run(["curl", "-o", "cache/alpine-rootfs-aarch64.tar.gz", "https://dl-cdn.alpinelinux.org/alpine/v3.25/releases/aarch64/alpine-minirootfs-3.25.1-aarch64.tar.gz"])
    elif arch == "armhf":
        subprocess.run(["curl", "-o", "cache/alpine-rootfs-armhf.tar.gz", "https://dl-cdn.alpinelinux.org/alpine/v3.25/releases/armhf/alpine-minirootfs-3.25.1-armhf.tar.gz"])
    elif arch == "armv7":
        subprocess.run(["curl", "-o", "cache/alpine-rootfs-armv7.tar.gz", "https://dl-cdn.alpinelinux.org/alpine/v3.25/releases/armv7/alpine-minirootfs-3.25.1-armv7.tar.gz"])
    elif arch == "loongarch64":
        subprocess.run(["curl", "-o", "cache/alpine-rootfs-loongarch64.tar.gz", "https://dl-cdn.alpinelinux.org/alpine/v3.25/releases/loongarch64/alpine-minirootfs-3.25.1-loongarch64.tar.gz"])
    elif arch == "ppc64le":
        subprocess.run(["curl", "-o", "cache/alpine-rootfs-ppc64le.tar.gz", "https://dl-cdn.alpinelinux.org/alpine/v3.25/releases/ppc64le/alpine-minirootfs-3.25.1-ppc64le.tar.gz"]) 
    elif arch == "riscv64":
        subprocess.run(["curl", "-o", "cache/alpine-rootfs-riscv64.tar.gz", "https://dl-cdn.alpinelinux.org/alpine/v3.25/releases/riscv64/alpine-minirootfs-3.25.1-riscv64.tar.gz"])
    elif arch == "s390x":
        subprocess.run(["curl", "-o", "cache/alpine-rootfs-s390x.tar.gz", "https://dl-cdn.alpinelinux.org/alpine/v3.25/releases/s390x/alpine-minirootfs-3.25.1-s390x.tar.gz"])
    elif arch == "x86":
        subprocess.run(["curl", "-o", "cache/alpine-rootfs-x86.tar.gz", "https://dl-cdn.alpinelinux.org/alpine/v3.25/releases/x86/alpine-minirootfs-3.25.1-x86.tar.gz"])
    elif arch == "x86_64":
        subprocess.run(["curl", "-o", "cache/alpine-rootfs-x86_64.tar.gz", "https://dl-cdn.alpinelinux.org/alpine/v3.25/releases/x86_64/alpine-minirootfs-3.25.1-x86_64.tar.gz"])
    else:
        print("Wrong choice")
        s_arch()

def s_de():
    print("do-to")

s_arch()
s_de()
