# test/test_resp_utils.py
import socket
import functools
from time import sleep

SERVER_HOST = '127.0.0.1'
SERVER_PORT = 4221

# --- TEST UTILS ---
def send_http_request(http_request: str) -> str:
    with socket.create_connection((SERVER_HOST, SERVER_PORT), timeout=3) as sock:
        sock.sendall(http_request)
        response = sock.recv(4096)
        print(f"Sent: {http_request} -> Received: {response}")
        return response
    
def run_multiple_commands(args: tuple[list,bytes]):
    for command, expected_response in args:
        response = send_http_request(command)
        assert response == expected_response

def multi_command_test(test_func):
    """Decorator to run a test that sends multiple Redis commands and checks expected responses."""
    @functools.wraps(test_func)
    def wrapper():
        print(f"Executing: {test_func.__name__}")
        args = test_func()  # The test returns the (command, expected_response) list
        run_multiple_commands(args)
    return wrapper

# --- ACTUAL TESTS, functions that start with test_XXXX ---

@multi_command_test
def test_simple_ping():
    return [
        (b"PING",b"HTTP/1.1 200 OK\r\n\r\n")
    ]