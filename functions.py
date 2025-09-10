# ---- FUNCIONES REVERSIBLES ----
def fr1(x, k): return (x ^ k) % 256
def fr2(x, k): return (x + k) % 256
def fr3(x, k): return (x - k) % 256

def fr2_inv(y, k): return (y - k) % 256
def fr3_inv(y, k): return (y + k) % 256
# fr1 es auto-inversa


def encrypt_char(char: str, keys: list[int], PSN: int) -> str:
    x = ord(char)
    functions = [fr1, fr2, fr3]
    N = len(functions)

    # Rotar según PSN
    order = [(functions[(i + PSN - 1) % N], keys[i % len(keys)]) for i in range(N)]
    for func, k in order:
        x = func(x, k)
    return chr(x)

def encrypt_message(message: str, keys: list[int], PSN: int) -> str:
    return ''.join(encrypt_char(c, keys, PSN) for c in message)

def decrypt_char(char: str, keys: list[int], PSN: int) -> str:
    y = ord(char)
    functions = [fr1, fr2, fr3]
    inverses = [fr1, fr2_inv, fr3_inv]
    N = len(functions)

    order = [(functions[(i + PSN - 1) % N], keys[i % len(keys)], inverses[(i + PSN - 1) % N]) for i in range(N)]
    for _, k, inv in reversed(order):
        y = inv(y, k)
    return chr(y)

def decrypt_message(message: str, keys: list[int], PSN: int) -> str:
    return ''.join(decrypt_char(c, keys, PSN) for c in message)
