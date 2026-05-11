import streamlit as st
import requests

API_URL = "http://localhost:8000"


st.title(" Network Tool (FastAPI + Scapy)")



st.header("📡 Analyse de réseau")

network = st.text_input("Enter CIDR (ex: 192.168.1.0/24)")

if st.button("Analyser"):

    r = requests.get(f"{API_URL}/network/info", params={"network": network})

    if r.status_code == 200:
        data = r.json()

        st.success("Network analyzed successfully")

        st.write("### Résultats")
        st.dataframe({
            "Network": [data["network_address"]],
            "Broadcast": [data["broadcast_address"]],
            "Gateway": [data["gateway"]],
            "Hosts count": [data["num_hosts"]],
        })

        st.write("### First 5 hosts")
        st.table(data["hosts"])

    else:
        st.error(r.json()["detail"])


st.header("🖧 Résolution MAC")

ip = st.text_input("Enter IP address")

if st.button("Résoudre MAC"):

    r = requests.get(f"{API_URL}/mac", params={"ip": ip})

    if r.status_code == 200:
        data = r.json()
        st.success(f"MAC Address: {data['mac']}")

    else:
        st.warning("Host not found or unreachable")