\# HomeSOC Lab — Infrastructure Documentation



\## Hardware Environment



\- Physical host: Windows 11

\- Physical memory: 32 GB DDR5

\- Virtualization platform: Oracle VirtualBox

\- Security testing environment: Kali Linux WSL 2



\## SOC-SERVER



\- Operating system: Ubuntu Server 24.04 LTS

\- IP address: 192.168.100.10

\- RAM: 8 GB

\- Storage: 100 GB virtual disk

\- Wazuh version: 4.14.11



Services:



\- wazuh-manager

\- wazuh-indexer

\- wazuh-dashboard

\- filebeat



\## LINUX-TARGET



\- Operating system: Ubuntu 20.04.6 LTS

\- IP address: 192.168.100.20

\- RAM: 4 GB

\- Wazuh Agent ID: 002

\- Suricata version: 8.0.8

\- Monitoring interface: enp0s8



Security components:



\- Wazuh Agent

\- Auditd

\- Suricata IDS

\- UFW Firewall

\- OpenSSH

\- File Integrity Monitoring

\- Python Active Response



Monitored directory: /opt/homesoc/



\## WIN11-HOST



\- Operating system: Windows 11 Pro

\- Laboratory IP address: 192.168.100.1

\- Wazuh Agent ID: 001

\- Microsoft Sysmon

\- Windows security event collection



\## Network Services



| Port | Protocol | Purpose |

|---|---|---|

| 22 | TCP | SSH administration |

| 443 | TCP | Wazuh Dashboard |

| 1514 | TCP | Wazuh agent communication |

| 1515 | TCP | Wazuh agent enrollment |



\## Backup Strategy



Configuration archives are stored outside the public repository. SHA-256 checksums are used for archive integrity verification.



VirtualBox snapshots provide additional recovery points.



Full disaster recovery and restoration testing remain pending.



\## Known Limitations



\- Single-node SIEM deployment without high availability.

\- Suricata visibility is limited to the monitored Linux interface.

\- Windows and Kali WSL may share the same observed source IP.

\- Ubuntu 20.04 requires additional maintenance consideration due to its lifecycle.

\- All tests are conducted within an authorized personal laboratory.

