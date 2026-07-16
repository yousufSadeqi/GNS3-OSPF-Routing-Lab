# GNS3 OSPF Routing Lab Builder

A Python script that automatically creates an OSPF routing topology in GNS3 using the GNS3 REST API.

The script builds the complete lab environment, including Cisco routers, switches, PCs, connections, and network labels, so you can focus on configuring and learning OSPF instead of manually creating the topology.

## Features

* Creates a GNS3 project (or reuses an existing one)
* Adds four Cisco C7200 routers
* Adds two Ethernet switches
* Adds four VPCS hosts
* Automatically connects all devices
* Creates router-to-router links for OSPF practice
* Adds network address labels to the topology
* Starts all devices automatically after creation
* Prepares a topology for practicing OSPF configuration and troubleshooting

## Requirements

* Python 3.8 or later
* GNS3 installed and running
* GNS3 server API enabled
* The following templates must already exist in GNS3:

  * Cisco C7200
  * Ethernet Switch
  * VPCS

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd <repository-folder>
```

Create a virtual environment (recommended):

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

Install the required dependency:

```bash
pip install requests
```

Or create a `requirements.txt` file containing:

```text
requests
```

Then install it with:

```bash
pip install -r requirements.txt
```

## Configuration

Before running the script, update the following variables if needed:

```python
SERVER = "http://127.0.0.1:3080"
AUTH = ("username", "password")
PROJECT_NAME = "OSPF Routing protocol"
```

* `SERVER` should point to your GNS3 server.
* `AUTH` should contain your GNS3 API username and password.
* `PROJECT_NAME` is the name of the project that will be created or reused.

## Important

Make sure GNS3 is already open and running before executing the script.

The Python script connects to the GNS3 server through the API. If GNS3 is not running, the script will not be able to create the topology.

## Running the Script

Run the script with:

```bash
python main.py
```

If successful, the output will end with:

```text
All machines should now be running.
```

## Topology

The script creates:

### Routers

* 4 Cisco C7200 routers

  * R1
  * R2
  * R3
  * R4

### Switches

* 2 Ethernet switches

  * SW1
  * SW4

### PCs

* 4 VPCS hosts

  * PC1
  * PC2
  * PC7
  * PC8


## Network Design

### Router-to-Router Connections

```
R1 ↔ R2

Network:
10.0.12.0/30


R1 ↔ R3

Network:
10.0.13.0/30


R2 ↔ R4

Network:
10.0.24.0/30


R3 ↔ R4

Network:
10.0.34.0/30
```

### LAN Networks

```
R1 LAN:

192.168.1.0/24


R4 LAN:

192.168.2.0/24
```

## OSPF Practice Topics

This topology is designed to practice:

* OSPF configuration
* OSPF Router ID
* OSPF network statements
* Wildcard masks
* OSPF neighbor relationships
* Route verification
* OSPF troubleshooting
* OSPF cost manipulation
* Equal Cost Multi-Path (ECMP) load balancing

## What This Script Does NOT Configure

The script only builds the GNS3 topology.

You still need to manually configure:

* Router interface IP addresses
* Router IDs
* OSPF process configuration
* OSPF network statements
* PC IP addresses
* Default gateways

Example OSPF configuration:

```bash
router ospf 1

router-id 1.1.1.1

network 10.0.12.0 0.0.0.3 area 0
network 10.0.13.0 0.0.0.3 area 0
network 192.168.1.0 0.0.0.255 area 0
```

## Troubleshooting

### Template Not Found

Make sure these templates exist in GNS3:

* Cisco C7200
* Ethernet Switch
* VPCS


### Router Image Error

The script uses a Cisco C7200 image.

Make sure your IOS image is already imported into GNS3.

Expected image example:

```
c7200-advipservicesk9-mz.152-4.S5.image
```


### API Connection Error

Check:

```python
SERVER
AUTH
```

Make sure your GNS3 server address, username, and password are correct.


## Notes

* The topology is designed for CCNA-level OSPF practice.
* If a project with the same name already exists, the script will reuse it instead of creating a new project.
* Device boot time depends on your computer resources and GNS3 configuration.
* This project focuses on automation to save time and avoid repetitive manual topology creation.

## Related Video

OSPF Routing Protocol Configuration and Troubleshooting in GNS3:

https://youtu.be/nmOSajF84vs


## Author

Yousuff Sadeqi

GitHub:
https://github.com/yousufSadeqi/

LinkedIn:
https://www.linkedin.com/in/yousuf-sadeqi-460252381/

Twitter/X:
https://x.com/NetPluswithYous

Website:
https://www.credizz.com/