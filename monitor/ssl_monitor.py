import socket
import ssl
from datetime import datetime



def get_ssl_info(hostname, port=443):
    try:
        #Creating a secure SSL context
        context = ssl.create_default_context()

        # open the TCP connection
        with socket.create_connection((hostname, port), timeout=5) as sock:
            with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                cert = ssock.getpeercert()

        # Extracting relevant information
        subject = dict(x[0] for x in cert.get("subject", []))
        issuer = dict(x[0] for x in cert.get("issuer", []))
        not_before = datetime.strptime(cert["notBefore"], "%b %d %H:%M:%S %Y %Z")
        not_after = datetime.strptime(cert["notAfter"], "%b %d %H:%M:%S %Y %Z")

        return {
            "hostname": hostname,
            "port": port,
            "subject": subject,
            "issuer": issuer,
            "Valid_from": not_before,
            "Valid_until": not_after,
            "Serial_number": cert.get("serial_number", ""),
            "Version": cert.get("version", ""),
        }
    except ssl.SSLError as e:
        return {"Error": str(e)}
    except socket.timeout:
        return {"Error": "Timeout"}
    except Exception as e:
        return {"Error": str(e)}
