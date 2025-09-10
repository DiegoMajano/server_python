import socket
import functions

def start_server(host="127.0.0.1", port=5000):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((host, port))
        s.listen()
        print(f"Servidor TCP escuchando en {host}:{port}")

        while True:
            conn, addr = s.accept()
            with conn:
                data = conn.recv(4096).decode("utf-8").strip()
                print(f"Recibido: {data}")

                try:
                    dev_id, msg_type, psn, keys_str, payload = data.split("|")
                    psn = int(psn)
                    keys = [int(k) for k in keys_str.split(",")]

                    plain = functions.decrypt_message(payload, keys, psn)

                    response = f"{dev_id}|OK|{plain}"
                except Exception as e:
                    response = f"ERR|{str(e)}"

                conn.sendall(response.encode("utf-8"))

if __name__ == "__main__":   # 🔑 esto es importante
    start_server()