# antivirus_simulation.py

VIRUS_SIGNATURES = [
    "malware",
    "trojan",
    "keylogger",
    "ransomware",
    "virus_code_123",
    "spyware",
    "backdoor",
    "rootkit"
]

def scan_file(filepath):
    print(f"\n Scanning: {filepath}")
    try:
        with open(filepath, 'r') as f:
            content = f.read().lower()
        
        threats_found = []
        for signature in VIRUS_SIGNATURES:
            if signature in content:
                threats_found.append(signature)
        
        if threats_found:
            print(f" THREAT DETECTED! Signatures: {threats_found}")
        else:
            print(" File is CLEAN. No threats found.")
    
    except FileNotFoundError:
        print(" File not found!")

scan_file("test_clean.txt")
scan_file("test_virus.txt")