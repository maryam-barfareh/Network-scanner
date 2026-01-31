import socket
import ipaddress
import subprocess


def get_host_ip():
    """
    Get local host IP address using hostname
    """
    hostname = socket.gethostname()
    return socket.gethostbyname(hostname)


def get_network_range(host_ip, cidr=24):
    """
    Get IPv4 network range from host IP
    """
    return ipaddress.IPv4Network(f"{host_ip}/{cidr}", strict=False)


def ping_ip(ip):
    """
    Ping an IP address
    Returns True if host is alive
    """
    try:
        respond = subprocess.run(
            ["ping", "-c", "1", ip],   # Windows: ["ping", "-n", "1", ip]
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        return respond.returncode == 0
    except Exception:
        return False


def get_hostname(ip):
    """
    Resolve hostname from IP
    """
    try:
        return socket.gethostbyaddr(ip)[0]
    except Exception:
        return None


def scan_network(network):
    """
    Scan the network and return active hosts
    """
    active_hosts = []

    for ip in network.hosts():
        ip_str = str(ip)
        if ping_ip(ip_str):
            hostname = get_hostname(ip_str)
            active_hosts.append({
                "ip": ip_str,
                "hostname": hostname
            })

    return active_hosts


def main():
    print(" Network Scanner Started\n")

    host_ip = get_host_ip()
    print(f"Host IP: {host_ip}")

    network = get_network_range(host_ip)
    print(f"Network Range: {network}\n")

    active_hosts = scan_network(network)

    print(" Active Hosts:\n")
    for host in active_hosts:
        if host["hostname"]:
            print(f"{host['ip']}  --->  {host['hostname']}")
        else:
            print(f"{host['ip']}  --->  Hostname not found")

    print(f"\n Total Active Hosts: {len(active_hosts)}")


if __name__ == "__main__":
    main()
