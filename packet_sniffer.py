from scapy.all import sniff, ARP 
ip_mac_table = {}

def show_packet(packet):
    print(packet.summary())
    
    if packet.haslayer(ARP) and packet[ARP].op == 2:
        ip = packet[ARP].psrc
        mac = packet[ARP].hwsrc
        if ip in ip_mac_table:
            if ip_mac_table[ip] != mac:
                print(f"WARNING ARP SPOOFING DETECTED! IP:{ip}")
            else:
                ip_mac_table[ip] = mac
                
sniff(count=20, prn=show_packet)