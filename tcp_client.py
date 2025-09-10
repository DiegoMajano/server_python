import socket
import functions

def send_request(dev_id, msg_type, psn, keys, plaintext, host="127.0.0.1", port=5000):
    # cifrar payload antes de enviar
    payload = functions.encrypt_message(plaintext, keys, psn)
    req = f"{dev_id}|{msg_type}|{psn}|{','.join(map(str, keys))}|{payload}"

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((host, port))
        s.sendall(req.encode("utf-8"))
        resp = s.recv(4096).decode("utf-8")
        return resp

if __name__ == "__main__":
    resp = send_request("123", "MSG", 2, [5,10,20], "Hola Diego!")
    print("Respuesta del servidor:", resp)
