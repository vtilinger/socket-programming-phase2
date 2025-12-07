
# TLS CLIENT IMPLEMENTATION
# Vanja Tilinger

# This client:
# 1. Creates a TLS context for secure communication.
# 2. Wraps a normal TCP socket into a TLS socket.
# 3. Connects to the TLS server (performing the TLS handshake automatically).
# 4. Sends an encrypted message to the server.
# 5. Receives and decrypts the server's encrypted response.
# 6. Closes the secure connection.



import socket
import ssl
import sys



SERVER_IP_ADD = "10.10.10.100"   # Server's TLS IP address
PORT = 4443                      # TLS port number



# 1.Sets up the SSL context for the client.
def setup_tls_context():
    
    print("  CLIENT   Step 1: Creating TLS context...")
    print()
    try:
        # Create a default context 
        context = ssl.create_default_context()
        
      
        context.check_hostname = False
        context.verify_mode = ssl.CERT_NONE
        
        print('  CLIENT   Context ready .')
        print()
        return context
    except Exception as e:
        print(f'  CLIENT  ERROR configuring TLS context: {e}')
        print()
        sys.exit(1)



# 2.Creates a raw TCP socket, wraps it, and connects securely to the server.
def create_and_connect_tls_socket(context):
 
    print(f'  CLIENT  Step 2: Creating TCP socket and connecting to {SERVER_IP_ADD}:{PORT}...')
    print()
    
    try:
        # Create a standard TCP socket
        raw_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # Wrap the socket. The TLS handshake happens inside the .connect() call.
        tls_sock = context.wrap_socket(raw_sock, server_hostname=SERVER_IP_ADD)
        
        # Connect and perform the TLS handshake
        tls_sock.connect((SERVER_IP_ADD, PORT))
        
        print('  CLIENT   Step 3: TLS handshake completed. ' \
                                 'Channel is encrypted.')
        print()
        return tls_sock
    
    except ssl.SSLError as e:
        print(f'  CLIENT   SSL ERROR during handshake: {e}')
        print()
        sys.exit(1)
    except socket.error as e:
        print(f'  CLIENT   CONNECTION ERROR: {e}')
        sys.exit(1)
        print()
    except Exception as e:
        print(f'  CLIENT  UNEXPECTED ERROR: {e}')
        print()
        sys.exit(1)



# STEP 3–6: SEND MESSAGE, RECEIVE REPLY, CLOSE CONNECTION

def main():
    # 1. Setup TLS Context
    context = setup_tls_context()

    # 2. Connect Securely
    tls_sock = create_and_connect_tls_socket(context)

    try:
        # 3. Send Message
        message = input('\n  CLIENT  Enter message to send: ')
        print()
        print(f'  CLIENT  Step 4: Sending message over TLS: {message!r}')
        print()
        tls_sock.send(message.encode())

        # 4. Receive Reply
        reply = tls_sock.recv(4096).decode()
        print(f'  CLIENT  Step 5: Got reply from server (decrypted): {reply!r}')
        print()

    except Exception as e:
        print(f'  CLIENT   Communication Error: {e}')
        print()
    finally:
        # 5. Close Connection
        tls_sock.close()
        print('  CLIENT  Step 6: Connection closed.')


if __name__ == "__main__":
    main()