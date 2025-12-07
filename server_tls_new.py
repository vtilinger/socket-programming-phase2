

#TLS SERVER IMPLEMENTATION
#Vanja Tilinger

#This server:
#1. Checks for existing TLS certificate and  key.
#2. Generates new certificate and key automatically if missing.
#3. Creates a TCP socket and listens on port 4443.
#4. Loads TLS context using server.crt and server.key.
#5. Accepts incoming TCP connections.
#6. Upgrades them to TLS connections (wrap_socket).
#7. Performs full TLS handshake.
#8. Receives encrypted messages, decrypts them, and sends encrypted replies.





import ssl
import os
import subprocess
import socket
import sys 

SERVER_IP_ADD ='0.0.0.0' # Listening on all interfaces
PORT = 4443              # TLS port
CERT_FILE = 'server.crt' # Certificate 
KEY_FILE = 'server.key'  # Key



# Step 1: Generate or Verify Certificates
def generate_new_certificate():
    if os.path.exists(CERT_FILE) and os.path.exists(KEY_FILE):
        print("    SERVER    " 'Certificate and Key already generated')
        print()
        return 

    print("    SERVER    " 'NO CERTIFICATE OR KEY EXIST')
    print("    SERVER    " 'Generating new KEY and CERTIFICATE')
    print()

    cmd = [
        'openssl', 'req',
        '-newkey', 'rsa:2048',
        '-nodes',
        '-x509',
        '-days', '365',
        '-keyout', KEY_FILE,
        '-out', CERT_FILE,
        '-subj', '/CN=10.10.10.100'
    ]

    try:
        subprocess.run(cmd, check=True, text=True, capture_output=True)
        print('SERVER     NEW KEY AND CERTIFICATE Generated ')
        print()

    except subprocess.CalledProcessError as e:
        print('  SERVER    ' f'ERROR Generating Certificate: {e.stderr}')
        print()
        sys.exit(1) 

    except FileNotFoundError:
        print('SERVER    ERROR : The openssl command not found. ')
        print("Ensure OpenSSL is installed and in your system's PATH.")
        print()
        sys.exit(1) 


# Step 2: Create TCP Socket 

def tcp_connect():
    print('  SERVER    Step 2: Creating TCP socket...')
    print()

    try:
        # Create socket
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1) 
        sock.bind((SERVER_IP_ADD, PORT))
        sock.listen(5)
   
        print(f'  SERVER    Step 3: Listening on {SERVER_IP_ADD}:{PORT} (TCP ready).') 
        print()
        return sock

    except socket.error as e:
        # Error if socket NOT created
        print(f'  SERVER    SOCKET ERROR during setup: {e}') 
        print()
        sys.exit(1) 


# Step 3: Load SSL Context 
def tls_context_setup():
    print('  SERVER    Step 4: Creating and loading SSL context.')
    print()

    try:
        # Create TLS server context
        context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        context.load_cert_chain(certfile=CERT_FILE, keyfile=KEY_FILE)
        print('  SERVER    Step 5: Certificate and key successfully loaded into context.')
        print()
        return context
    
    except ssl.SSLError as e:
        # Added context to the error message
        print(f'  SERVER    SSL ERROR: Could not load certificate or key. {e}')
        print() 
        sys.exit(1) 

# Main server function
def main():
    # 1. Certificate Check/Generation
    print('    SERVER    Step 1: Checking certificates...')
    print()
    generate_new_certificate()

    # 2. Setup TCP and SSL Context
    listen_sock = tcp_connect()
    ssl_context = tls_context_setup()

    # 3. Server Loop: Accept and Process Secure Connections
    while True:
        print('\n    SERVER    Waiting for a client to connect...')
        print()

        # Accept the raw TCP connection
        try:
            client_sock, addr = listen_sock.accept()
            print(f'  SERVER    TCP connection established from {addr}.')
            print()
        except socket.error as e:
            # Handle socket errors during accept 
            print(f'  SERVER    Error accepting connection: {e}')
            print()
            continue

        # Wrap the socket to perform the TLS Handshake
        try:
            # Perform handshake
            tls_conn = ssl_context.wrap_socket(client_sock, server_side=True)
            print('  SERVER    Step 6: TLS handshake done. Channel is encrypted.')
            print()

            # Receive and process data securely
            data = tls_conn.recv(4096).decode()
            if data:
                print(f'  SERVER    Step 7: Received (decrypted): {data!r}')
                print()

                reply = f"Server received: {data}"
                tls_conn.send(reply.encode())
                print('  SERVER    Step 8: Encrypted reply sent.')
                print()

            tls_conn.close()
            print(f'  SERVER    Connection closed with {addr}.')
            print()

        # TLS handshake or communication error
        except ssl.SSLError as e:
            print(f'  SERVER    SSL Error during connection or handshake: {e}')
            print()
            client_sock.close()
        except Exception as e:
            print(f'  SERVER    Unexpected communication error: {e}')
            print()
            client_sock.close()


if __name__ == "__main__":
    main()