import string

keyspace = string.ascii_letters + string.digits

# Storing all letters & digits in a dictionary to help in shifting
keyspace_dict = {}
for x in range(len(keyspace)): keyspace_dict[x] = keyspace[x]

def decipher(text,key):
    decipher_table = {}
    last_len = len(keyspace_dict) - key
    for x in range(len(keyspace)):
        decipher_table[keyspace[x]] = keyspace_dict[x-key] if x>=key else keyspace_dict[last_len+x]
    decipher_text = "".join(decipher_table[x] for x in text)
    return decipher_text