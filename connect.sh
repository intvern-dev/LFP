sudo ip addr add 192.168.137.1/24 dev enp0s26u1u4
sudo ip link set enp0s26u1u4 up
ssh-keygen -R 192.168.137.2
ssh root@192.168.137.2
