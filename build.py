import subprocess
from pathlib import Path

Path("cache").mkdir(parents=True, exist_ok=True)
Path("rootfs").mkdir(parents=True, exist_ok=True)

a_arch = ["aarch64", "armhf", "armv7", "loongarch64", "ppc64le", "riscv64", "s390x", "x86_64", "x86"]

def s():
    print("Choose architecture.")
    print("Available architecture (9): aarch64, armhf, armv7, loongarch64, ppc64le, riscv64, s390x, x86_64, x86.")
    arch = input("Architecture: ")
    while arch not in a_arch:
        print("Unknown architecture")
        arch = input("Architecture: ")
    Path(f"rootfs/{arch}").mkdir(parents=True, exist_ok=True)

    subprocess.run(["curl", "-z", f"./cache/alpine-rootfs-{arch}.tar.gz", "-o", f"cache/alpine-rootfs-{arch}.tar.gz", f"https://dl-cdn.alpinelinux.org/alpine/v3.25/releases/{arch}/alpine-minirootfs-3.25.1-{arch}.tar.gz"])
    subprocess.run(["sudo", "tar", "-xpzf", f"cache/alpine-rootfs-{arch}.tar.gz", "-C" f"./rootfs/{arch}"])


    print("Where your screen? (like: /dev/fb0)")
    global screen
    screen = input("Screen: ")

    print("Where your touchscreen? (like: /dev/input/event0)")
    global touchscreen
    touchscreen = input("Touchscreen: ")

    print("Where your power button? (like: /dev/input/event1)")
    global button
    button = input("Power Button: ")

    print("Where your volume button (like: /dev/input/event2)")
    global volume
    volume = input("Volume button: ")

s()
