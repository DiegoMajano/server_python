def fr1(x, k): return (x ^ k) % 256 # XOR MOD 256
def fr2(x, k): return (x + k) % 256 # SUM MOD 256
def fr3(x, k): return (x - k) % 256 # SUB MOD 256
def fr4(x, k): return ((x >> 3) ^ k) % 256 # RSHIFT 3 MOD 256
def fr5(x, k): return ((x << 1) + k) % 256 # LSHIFT 1 MOD 256
def fr6(x, k): return (x & k) % 256 # AND MOD 256

# Encripta caracter por caracter
def encrypt_char(char: str, keys: list[int], PSN: int) -> str:
    # Encripta un solo carácter
    x = ord(char)  # Convertir carácter a número
    functions = [fr1, fr2, fr3, fr4, fr5]
    N = len(functions)

    # Rotar funciones según PSN
    order = [(functions[(i + PSN - 1) % N], keys[i % len(keys)]) for i in range(N)]
    
    # Aplicar funciones en orden
    for func, k in order:
        x = func(x, k)

    return chr(x)

# Unifica todos los caracteres cifrados
def encrypt_message(message: str, keys: list[int], PSN: int) -> str:
    # Encripta todo un string
    return ''.join(encrypt_char(c, keys, PSN) for c in message)