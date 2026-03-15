from scapy.all import *

def packet_callback(packet):

    if packet.haslayer(IP):
        src = packet[IP].src
        dst = packet[IP].dst

        print("\nPacket Captured")
        print("Source IP:", src)
        print("Destination IP:", dst)

        if packet.haslayer(TCP):
            print("Protocol: TCP")

        elif packet.haslayer(UDP):
            print("Protocol: UDP")

        elif packet.haslayer(ICMP):
            print("Protocol: ICMP")

sniff(prn=packet_callback, store=False)