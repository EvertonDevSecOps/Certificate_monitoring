from monitor.ssl_monitor import get_ssl_info


if __name__ == "__main__":
    hostname = "www.google.com"
    info = get_ssl_info(hostname)

    if "Error" in info:
        print("error")
    else:
        print(f"Certificado de {hostname}:")
        print("Porta", info["port"])
        print("Sujeito:", info["subject"])
        print("Emissor:", info["issuer"])
        print("Válido de:", info["Valid_from"])
        print("Válido até:", info["Valid_until"])
        print("Número de série:", info["Serial_number"])
        print("Vensão", info["Version"])
