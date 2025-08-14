import random
import sympy
import time
import matplotlib.pyplot as plt

class RSA:
    def __init__(self, key_size=1024):
        self.key_size = key_size
        self.p = self._generate_prime()
        self.q = self._generate_prime()
        while self.q == self.p:
            self.q = self._generate_prime()
        self.n = self.p * self.q
        self.phi = (self.p - 1) * (self.q - 1)
        self.e = self._choose_e()
        self.d = pow(self.e, -1, self.phi)
        self.public_key = (self.e, self.n)
        self.private_key = (self.d, self.n)

    def _generate_prime(self):
        return sympy.randprime(2**(self.key_size//2-1), 2**(self.key_size//2))

    def _choose_e(self):
        e = 65537
        if sympy.gcd(e, self.phi) == 1:
            return e
        for e in range(3, self.phi, 2):
            if sympy.gcd(e, self.phi) == 1:
                return e
        raise Exception("No valid e found")

    def encrypt(self, m):
        e, n = self.public_key
        return pow(m, e, n)

    def decrypt(self, c):
        d, n = self.private_key
        return pow(c, d, n)


def analyze_rsa_times():
    key_sizes = [1024, 2048, 3072, 4096, 5120]
    gen_times, enc_times, dec_times = [], [], []
    message = 123456789
    for size in key_sizes:
        start = time.time()
        rsa = RSA(key_size=size)
        gen_times.append(time.time() - start)
        start = time.time()
        c = rsa.encrypt(message)
        enc_times.append(time.time() - start)
        start = time.time()
        m = rsa.decrypt(c)
        dec_times.append(time.time() - start)
        assert m == message
    plt.plot(key_sizes, gen_times, label='Key Generation')
    plt.plot(key_sizes, enc_times, label='Encryption')
    plt.plot(key_sizes, dec_times, label='Decryption')
    plt.xlabel('Key Size (bits)')
    plt.ylabel('Time (seconds)')
    plt.title('RSA Operation Times vs Key Size')
    plt.legend()
    plt.grid(True)
    plt.savefig('rsa_times.png')
    plt.show()

if __name__ == "__main__":
    rsa = RSA(key_size=1024)
    print("Public Key:", rsa.public_key)
    print("Private Key:", rsa.private_key)
    message = 123456789
    ciphertext = rsa.encrypt(message)
    print("Ciphertext:", ciphertext)
    decrypted = rsa.decrypt(ciphertext)
    print("Decrypted:", decrypted)
    analyze_rsa_times()
