# HomeSOC Lab — Network Architecture

```mermaid

flowchart TD

    HOST["Physical Host — Windows 11"]

    subgraph HOST

        WIN["WIN11-HOST<br/>192.168.100.1<br/>Sysmon + Wazuh Agent 001"]

        KALI["Kali Linux WSL 2<br/>Security Testing"]

        subgraph VirtualBox

            SOC["SOC-SERVER<br/>192.168.100.10<br/>Ubuntu Server 24.04<br/>Wazuh 4.14.11"]

            LINUX["LINUX-TARGET<br/>192.168.100.20<br/>Ubuntu 20.04<br/>Wazuh Agent 002"]

            MANAGER["Wazuh Manager"]

            INDEXER["Wazuh Indexer"]

            DASH["Wazuh Dashboard"]

            IDS["Suricata IDS 8.0.8"]

            AUDIT["Auditd + FIM"]

            AR["Active Response"]

            FW["UFW / iptables"]

            SOC --- MANAGER

            MANAGER --> INDEXER

            INDEXER --> DASH

            LINUX --- IDS

            LINUX --- AUDIT

            LINUX --- AR

            AR --> FW

        end

    end

    WIN -->|"Security events TCP 1514"| MANAGER

    LINUX -->|"Security events TCP 1514"| MANAGER

    KALI -->|"Authorized test traffic"| LINUX

    MANAGER -->|"Response commands"| AR

    WIN -->|"HTTPS 443"| DASH

```

## Network Configuration

- Laboratory network: 192.168.100.0/24

- VirtualBox Host-only networking

- NAT used when Internet access is required

- SSH restricted to the laboratory network on LINUX-TARGET

- Suricata monitors the enp0s8 interface

- Wazuh agents communicate with the manager over TCP 1514

- Wazuh Dashboard is accessed over HTTPS

## Security Monitoring

Windows events, Sysmon telemetry, Linux authentication logs,

Auditd events, file integrity alerts and Suricata alerts

are collected and analyzed by Wazuh.

