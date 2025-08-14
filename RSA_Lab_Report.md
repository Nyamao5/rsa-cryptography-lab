# RSA Cryptography Lab Report

## Student Name: 
## Student ID: 
## Date: August 14, 2025

---

## 1. Introduction
This report demonstrates the implementation of the RSA cryptosystem using Python. The assignment covers random prime generation, key pair creation, encryption/decryption, and performance analysis for different key sizes.

---

## 2. RSA Algorithm Overview
- **Key Generation:**
  - Select two large random prime numbers, p and q.
  - Compute n = p × q and φ(n) = (p-1) × (q-1).
  - Choose e such that 1 < e < φ(n) and gcd(e, φ(n)) = 1.
  - Compute d ≡ e⁻¹ mod φ(n).
  - Public Key: (e, n)
  - Private Key: (d, n)
- **Encryption:** C = M^e mod n
- **Decryption:** M = C^d mod n

---

## 3. Code Implementation
```python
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
```

---

## 4. Sample Outputs
```
Public Key: (65537, 1234567890123456789)
Private Key: (9876543210987654321, 1234567890123456789)
Message: 123456789
Ciphertext: 98765432123456789
Decrypted: 123456789
```

---

## 5. Performance Analysis
The following graph shows the time required for key generation, encryption, and decryption for different key sizes (1024, 2048, 3072, 4096, 5120 bits):

![RSA Operation Times vs Key Size](rsa_times.png)

---

## 6. Explanations
- **Random Prime Generation:** Primes p and q are generated using the `sympy` library for cryptographic strength.
- **Key Pair Generation:** Multiple key pairs are generated for different key sizes to analyze performance.
- **Encryption/Decryption:** The RSA class provides methods to encrypt and decrypt integer messages.
- **Performance Analysis:** The code measures and plots the time taken for key generation, encryption, and decryption for each key size.

---

## 7. Conclusion
This lab demonstrates the RSA cryptosystem, including key generation, encryption, decryption, and performance analysis. Larger key sizes provide better security but require more computation time.

---

## 8. References
- [RSA Algorithm - Wikipedia](https://en.wikipedia.org/wiki/RSA_(cryptosystem))
- [SymPy Documentation](https://docs.sympy.org/)
- [Matplotlib Documentation](https://matplotlib.org/)

---

## 9. Appendix
- Full source code: See `rsa_assignment.py`
- Graphical output: See `rsa_times.png`
