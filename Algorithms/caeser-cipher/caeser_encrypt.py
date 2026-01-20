import string

keyspace = string.ascii_letters + string.digits

# Storing all letters & digits in a dictionary to help in shifting
keyspace_dict = {}
for x in range(len(keyspace)): keyspace_dict[x] = keyspace[x]

def generate_cipher(text,key):
    cipher_table = {}
    last_len = len(keyspace_dict) - key
    for x in range(len(keyspace)): 
        cipher_table[keyspace[x]] = keyspace_dict[x+key] if x<last_len else keyspace_dict[x-last_len]
    cipher_text = "".join(cipher_table[x] for x in text) 
    return cipher_text