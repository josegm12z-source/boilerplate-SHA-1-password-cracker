import hashlib


def crack_sha1_hash(hash, use_salts=False):
    with open('top-10000-passwords.txt') as f:
        passwords = [line.strip() for line in f]

    if use_salts:
        with open('known-salts.txt') as f:
            salts = [line.strip() for line in f]

    def sha1(s):
        return hashlib.sha1(s.encode()).hexdigest()

    for password in passwords:
        if not use_salts:
            if sha1(password) == hash:
                return password
        else:
            for salt in salts:
                if sha1(salt + password) == hash or sha1(password + salt) == hash:
                    return password

    return 'PASSWORD NOT IN DATABASE'