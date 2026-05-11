from fastapi import FastAPI, HTTPException
from ipaddress import ip_network
from scapy.all import ARP, Ether, srp

app = FastAPI()



@app.get("/network/info")
def network_info(network: str):

    try:
        net = ip_network(network, strict=False)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid network address")

    hosts = list(net.hosts())

    gateway = str(hosts[0]) if hosts else None

    result = {
        "network_address": str(net.network_address),
        "broadcast_address": str(net.broadcast_address),
        "gateway": gateway,
        "num_hosts": net.num_addresses - 2 if net.num_addresses > 2 else 0,
        "hosts": [str(ip) for ip in hosts[:5]]
    }

    return result



@app.get("/mac")
def get_mac(ip: str):

    arp_request = ARP(pdst=ip)
    broadcast = Ether(dst="ff:ff:ff:ff:ff:ff")
    packet = broadcast / arp_request

    answered, unanswered = srp(packet, timeout=2, verbose=False)

    if answered:
        mac = answered[0][1].hwsrc
        return {"ip": ip, "mac": mac}

    raise HTTPException(status_code=404, detail="Host not found or unreachable")