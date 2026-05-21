from cryptography.fernet import Fernet
import os

def get_key(key):
    return open(key, 'rb').read()

def get_dir(directory):
    d = []
    for r, _, f in os.walk(directory):
        for n in f:
            p = os.path.join(r, n)
            if n != 'ransomware.py' and n != 'decrypt.py' and n != 'READ_ME.txt':
                d.append(p)
    return d

def decrypt_file(file, key):
    f = Fernet(key)

    with open(file, 'rb') as fl:
        d = fl.read()
    
    decrypted_file = f.decrypt(d)
    
    with open(file, 'wb') as fl:
        fl.write(decrypted_file)

def main():
    k = get_key('C:/Users/pc/Documents/key.key')
    cd = os.getcwd()
    dl = get_dir(cd)

    for d in dl:
        decrypt_file(d, k)

    print(f'All files from {cd} were decrypted')

if __name__=='__main__':
    main()