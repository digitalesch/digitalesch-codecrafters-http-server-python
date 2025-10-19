import socket
import threading

class CreateServer():
    def __init__(self, host: str = 'localhost', port: int = 4221):
        self.host = host
        self.port = port
        self.start_server(host, port)

    # --- CLIENT HANDLING ---
    def client_thread(self,connection: socket.socket, address):
        try:
            print(f"[CONNECT]: {address}")
            buffer = b""
            while True:
                part = connection.recv(4096)
                if not part:
                    break
                buffer += part
                # parsed_buffer = parse_resp_strings(buffer)
                print(f"[RECV]: {buffer}")
                buffer = b"HTTP/1.1 200 OK\r\n\r\n"
                # resp = handle_command(parsed_buffer, address)
                print(f"[SEND]: {buffer}")
                connection.sendall(buffer)
                buffer = b""  # Reset buffer after processing
        finally:
            connection.close()
            print(f"[DISCONNECT]: {address}")

    # --- SERVER ---
    def start_server(self, host="127.0.0.1", port=4221):
        print(host, port)
        server = socket.create_server((host, port), reuse_port=True)
        print(f"Server listening on {host}:{port}")

        while True:
            conn, addr = server.accept()
            threading.Thread(target=self.client_thread, args=(conn, addr), daemon=True).start()

