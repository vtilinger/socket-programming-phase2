

### Socket Programming – Phase 2 (TLS)
### SAIT – ITS Network Programming Project  
### Author: Vanja Tilinger

# This repository contains the Python source code for **Project: Phase 2 – Securing a Client-Server Application with TLS**.  
# This phase extends the TCP version from Phase 1 by adding **Transport Layer Security (TLS)** to encrypt communication,    authenticate the server, and analyze the TLS handshake using Wireshark.



## Project Overview

# This assignment includes two Python scripts:

# server_tls.py  TLS-enabled server that checks for existing certificates and automatically generates a new RSA 2048-bit certificate and private key if none exist. It accepts TCP connections, performs the TLS handshake, decrypts incoming messages, and returns an encrypted response.

# client_tls.py  TLS-enabled client that creates a secure context, disables verification for the self-signed certificate used in this lab, wraps its TCP socket in TLS, performs the handshake, sends a message securely, and prints the decrypted server response.

# Both scripts were tested using two Ubuntu VMs running on VMware Workstation:

# Client VM IP: 10.10.10.50  
# Server VM IP: 10.10.10.100  
# TLS Port Used: 4443  



## How to Run the Programs

### Start the Server (on 10.10.10.100)

# bash
# python3 server_tls.py
