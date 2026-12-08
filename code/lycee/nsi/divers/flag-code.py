from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend

def decrypt_file(file_path, key):
    with open(file_path, 'rb') as file:
        cipher_text = file.read()

    backend = default_backend()
    cipher = Cipher(algorithms.AES(key), modes.CFB(b'\0' * 16), backend=backend)
    decryptor = cipher.decryptor()
    decrypted_data = decryptor.update(cipher_text) + decryptor.finalize()

    # Enregistrez le résultat décrypté dans un nouveau fichier
    decrypted_file_path = file_path.replace('.enc', '_decrypted.txt')
    with open(decrypted_file_path, 'wb') as decrypted_file:
        decrypted_file.write(decrypted_data)

    print(f"Fichier décrypté enregistré à : {decrypted_file_path}")

# Remplacez 'chemin_vers_le_fichier_chiffré' par le chemin de votre fichier chiffré
encrypted_file_path = 'chemin_vers_le_fichier_chiffré'

# Remplacez 'votre_clé_de_déchiffrement' par votre clé de déchiffrement
decryption_key = b'nmXnI7JUw29F6uRm1xKJfKqwr8igayxRmJU9bao14dk'

decrypt_file(encrypted_file_path, decryption_key)
