\# HomeSOC Lab — Network Architecture



```mermaid

flowchart TD

&#x20;   HOST\["Physical Host — Windows 11"]



&#x20;   subgraph HOST

&#x20;       WIN\["WIN11-HOST<br/>192.168.100.1<br/>Sysmon + Wazuh Agent 001"]

&#x20;       KALI\["Kali Linux WSL 2<br/>Security Testing"]



&#x20;       subgraph VirtualBox

&#x20;           SOC\["SOC-SERVER<br/>192.168.100.10<br/>Ubuntu Server 24.04<br/>Wazuh 4.14.11"]

&#x20;           LINUX\["LINUX-TARGET<br/>192.168.100.20<br/>Ubuntu 20.04<br/>Wazuh Agent 002"]



&#x20;           MANAGER\["Wazuh Manager"]

&#x20;           INDEXER\["Wazuh Indexer"]

&#x20;           DASH\["Wazuh Dashboard"]

&#x20;           IDS\["Suricata IDS 8.0.8"]

&#x20;           AUDIT\["Auditd + FIM"]

&#x20;           AR\["Active Response"]

&#x20;           FW\["UFW / iptables"]



&#x20;           SOC --- MANAGER

&#x20;           MANAGER --> INDEXER

&#x20;           INDEXER --> DASH



&#x20;           LINUX --- IDS

&#x20;           LINUX --- AUDIT

&#x20;           LINUX --- AR

&#x20;           AR --> FW

&#x20;       end

&#x20;   end



&#x20;   WIN -->|"Security events TCP 1514"| MANAGER

&#x20;   LINUX -->|"Security events TCP 1514"| MANAGER

&#x20;   KALI -->|"Authorized test traffic"| LINUX

&#x20;   MANAGER -->|"Response commands"| AR

&#x20;   WIN -->|"HTTPS 443"| DASH

```



\## Network Configuration



\- Laboratory network: 192.168.100.0/24

\- VirtualBox Host-only networking

\- NAT used when Internet access is required

\- SSH restricted to the laboratory network on LINUX-TARGET

\- Suricata monitors the enp0s8 interface

\- Wazuh agents communicate with the manager over TCP 1514

\- Wazuh Dashboard is accessed over HTTPS



\## Security Monitoring



Windows events, Sysmon telemetry, Linux authentication logs,

Auditd events, file integrity alerts and Suricata alerts

are collected and analyzed by Wazuh.



