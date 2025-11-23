import requests
import ssl
import socket

def check_http(url):
    try:
        resp = requests.get(url, timeout=5)
        print("Status Code:", resp.status_code)
        print("Headers:")
        for k, v in resp.headers.items():
            print(f"  {k}: {v}")
    except Exception as e:
        print("HTTP Error:", e)

def check_tls(domain):
    try:
        ctx = ssl.create_default_context()
        with socket.create_connection((domain, 443), timeout=5) as sock:
            with ctx.wrap_socket(sock, server_hostname=domain) as ssock:
                cert = ssock.getpeercert()
                print("\nTLS Certificate Info:")
                print("  Issuer:", cert.get("issuer"))
                print("  Subject:", cert.get("subject"))
                print("  Valid from:", cert.get("notBefore"))
                print("  Valid until:", cert.get("notAfter"))
                print("  Protocol:", ssock.version())
    except Exception as e:
        print("TLS Error:", e)

url = input("Enter URL (e.g. https://example.com): ")
domain = url.replace("https://", "").replace("http://", "").split("/")[0]

check_http(url)
check_tls(domain)
