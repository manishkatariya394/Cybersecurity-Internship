from cryptography.fernet import Fernet

key = Fernet.generate_key()
print("Key:", key.decode())

with open("key.txt", "wb") as f:
    f.write(key)
    
fernet = Fernet(key)
message = "Hello! Ye mera secret message hai."
encrypted = fernet.encrypt(message.encode())
print("Encrypted:", encrypted.decode())

decrypted = fernet.decrypt(encrypted)
print("Decrypted:", decrypted.decode())