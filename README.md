# Python-port-scanner
# Simple Web Security Checker  
A minimal educational tool to inspect basic HTTP response headers and TLS certificate details of a domain **you own or have permission to test**.

This script is designed for **learning networking, HTTPS, and Python security basics**.  
It performs two safe operations:

1. **HTTP Inspection**  
   - Sends a GET request using `requests`  
   - Prints the response status code  
   - Lists all returned HTTP headers  

2. **TLS Certificate Inspection**  
   - Opens an SSL/TLS connection on port 443  
   - Retrieves certificate information (issuer, subject, validity dates)  
   - Prints the TLS protocol used (e.g., TLSv1.2 or TLSv1.3)

---

## Features
- Simple and beginner-friendly code  
- No external dependencies besides `requests`  
- 100% legal and safe when used on your own infrastructure  
- Perfect for learning:
  - HTTP basics  
  - TLS handshake  
  - Python `socket` and `ssl` modules  

---

## Requirements
- Python 3  
- Install the `requests` library:

```bash
pip install requests
