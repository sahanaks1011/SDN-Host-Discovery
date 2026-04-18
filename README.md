# SDN Host Discovery Service using POX Controller

## Project Overview
This project implements a Host Discovery Service in a Software Defined Network (SDN) using the POX controller. The system dynamically detects hosts connected to the network, maintains a host database, and updates network information in real time.

The controller listens to incoming packets and identifies new hosts based on their MAC addresses and switch-port mappings.

---

## Objectives
- Automatically detect hosts joining the network
- Maintain a dynamic host database
- Display host details (MAC, switch, port)
- Update host information in real-time
- Demonstrate traffic monitoring and analysis in SDN

---

## Technologies Used
- POX Controller
- Mininet
- Open vSwitch (OVS)
- Python
- Wireshark

---

## Working Principle
- The POX controller listens for PacketIn events
- When a packet arrives, the controller extracts:
  - Source MAC address
  - Switch ID
  - Port number
- If the host is new:
  - It is added to the host database
- Flow rules are installed in switches for forwarding
- The network updates dynamically as hosts communicate

---

## Experimental Setup

### Terminal 1 (Controller)
cd ~/pox  
./pox.py host_discovery  

### Terminal 2 (Mininet)
sudo mn --controller=remote --switch ovsk --mac  

---

## Demonstration Steps

### 1. Host Detection
Observe controller logs for new host entries

<img width="832" height="336" alt="Screenshot 2026-04-18 at 6 52 29 PM" src="https://github.com/user-attachments/assets/d1e0496b-30cd-4486-93c2-8dc6afa65122" />

---

### 2. Network Topology
nodes  
net  

<img width="832" height="308" alt="Screenshot 2026-04-18 at 6 53 51 PM" src="https://github.com/user-attachments/assets/fb6e6154-3d7b-411d-af9e-6e703bcb776a" />

---

### 3. Connectivity Test
pingall  

<img width="832" height="130" alt="Screenshot 2026-04-18 at 6 54 22 PM" src="https://github.com/user-attachments/assets/883af105-c042-48c1-9f0b-7d78e25b9c5c" />

---

### 4. Individual Ping
h1 ping -c 2 h2  

<img width="832" height="243" alt="Screenshot 2026-04-18 at 6 54 56 PM" src="https://github.com/user-attachments/assets/8618db08-5b34-4cc4-8b3e-61e196795593" />

---

### 5. Bandwidth Test
h1 iperf -s &  
h2 iperf -c h1 -t 5  

<img width="809" height="161" alt="Screenshot 2026-04-18 at 6 55 57 PM" src="https://github.com/user-attachments/assets/2452eca1-3d55-43e5-b184-93d69e306883" />

---

### 6. Flow Table Inspection
sudo ovs-ofctl dump-flows s1  

<img width="807" height="597" alt="Screenshot 2026-04-18 at 6 57 24 PM" src="https://github.com/user-attachments/assets/bea6f1e7-d7b4-42ca-a224-55715728f2de" />

---

### 7. Packet Analysis using Wireshark
Capture packets on interface s1-eth1 and observe ARP and ICMP packets

<img width="1368" height="867" alt="Screenshot 2026-04-18 at 6 59 24 PM" src="https://github.com/user-attachments/assets/5bda163f-e0fa-463d-8352-d3b0b80f4ebe" />

---

### 8. Host Blocking Scenario
The controller can be extended to block specific hosts based on their MAC address. When a host is blocked, the controller drops packets from that host and prevents communication in the network.

To demonstrate this:
- Modify the controller code to include a blocked MAC address
- Restart the controller and Mininet
- Run connectivity test again

Command:
pingall

Expected Result:
- Communication fails between hosts
- Packet loss is observed

<img width="1286" height="845" alt="Screenshot 2026-04-18 at 7 24 52 PM" src="https://github.com/user-attachments/assets/99baafd3-f719-415a-b33f-825dbe881655" />

---

## Key Observations
- Hosts are detected dynamically without manual configuration
- MAC-to-port mapping is maintained by the controller
- Flow rules are installed automatically in switches
- Network communication becomes efficient after flow setup
- Wireshark captures ARP requests and ICMP packets during communication

## Additional Observations
- Host blocking can be used to enforce network security policies
- The controller provides centralized control over traffic
- Unauthorized hosts can be restricted dynamically

---

## Features Implemented
- Dynamic host discovery
- Real-time host database update
- Flow rule installation
- Traffic monitoring and analysis

---

## Conclusion
This project demonstrates host discovery in an SDN environment using the POX controller. It shows how centralized control enables dynamic network management and efficient packet forwarding.

---

## Future Enhancements
- Host mobility detection
- Security policies such as host blocking
- Topology visualization
- Web-based monitoring interface

---

## Author
Sahana K S  
SDN Mini Project
