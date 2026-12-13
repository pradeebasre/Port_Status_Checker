
import socket

MAX_PORTS = 100


def parse_ports(text):
    text = text.strip()

    try:
        if "-" in text:
            start, end = (int(x) for x in text.split("-", 1))
        else:
            start = end = int(text)
    except ValueError:
        raise ValueError("Enter a valid port or range.")

    if start < 1 or end > 65535:
        raise ValueError("Ports must be between 1 and 65535.")

    if start > end:
        raise ValueError("Start port must be less than end port.")

    if end - start + 1 > MAX_PORTS:
        raise ValueError("Maximum 100 ports allowed.")

    return list(range(start, end + 1))


def check_port(host, port, timeout=1.0):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(timeout)

    try:
        result = s.connect_ex((host, port))
        return result == 0
    finally:
        s.close()


def main():
    host = input("Host (127.0.0.1 or scanme.nmap.org): ").strip()

    if host not in ("127.0.0.1", "scanme.nmap.org"):
        print("Error: Only 127.0.0.1 or scanme.nmap.org is allowed.")
        return

    try:
        ports = parse_ports(input("Port or range (e.g. 8000 or 20-25): "))
    except ValueError as err:
        print("Invalid port:", err)
        return

    try:
        resolved_host = socket.gethostbyname(host)
    except socket.gaierror:
        print("Error: Host name could not be resolved.")
        return

    for port in ports:
        print(
            f"{host}:{port}",
            "Open" if check_port(resolved_host, port) else "Closed"
        )


if __name__ == "__main__":
    main()

