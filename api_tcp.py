import socket

# --- funciones inversas ---
def fr1(x, k): return (x ^ k) % 256
def fr2_inv(x, k): return (x - k) % 256
def fr3_inv(x, k): return (x + k) % 256

# --- decryption ---
def decrypt_char(char: str, keys: list[int], PSN: int) -> str:
    y = ord(char)
    functions = [fr1, lambda x,k:(x+k)%256, lambda x,k:(x-k)%256]  # originales
    inverses = [fr1, fr2_inv, fr3_inv]
    N = len(functions)

    order = [(functions[(i + PSN - 1) % N], keys[i % len(keys)], inverses[(i + PSN - 1) % N]) for i in range(N)]
    
    for func, k, inv in reversed(order):
        y = inv(y, k)
    return chr(y)

def decrypt_message(message: str, keys: list[int], PSN: int) -> str:
    return ''.join(decrypt_char(c, keys, PSN) for c in message)

# --- servidor TCP ---
def start_server(host="127.0.0.1", port=5000, keys=[5,10,20], psn=1):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((host, port))
        s.listen()
        print(f"Servidor TCP en {host}:{port}")

        while True:
            conn, addr = s.accept()
            with conn:
                print(f"Conexión de {addr}")
                data = conn.recv(1024).decode("utf-8")
                print("Cifrado recibido:", data)

                plain = decrypt_message(data, keys, psn)
                conn.sendall(plain.encode("utf-8"))
