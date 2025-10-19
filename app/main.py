from utils.create_server import CreateServer

def main(host="127.0.0.1", port=4221):
    # You can use print statements as follows for debugging, they'll be visible when running tests.
    print("Logs from your program will appear here!")

    # Uncomment this to pass the first stage
    #
    # server_socket = socket.create_server(("localhost", 4221), reuse_port=True)
    # server_socket.accept() # wait for client
    server = CreateServer()
    server.start_server()
    # server = socket.create_server((host, port), reuse_port=True)

    # while True:
    #     conn, addr = server.accept()
    #     threading.Thread(target=client_thread, args=(conn, addr), daemon=True).start()

if __name__ == "__main__":
    main()
