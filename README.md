\# HomeSOC Lab — Security Operations Center



\## Project Overview



A hands-on cybersecurity home lab designed to simulate the core operations of a Security Operations Center (SOC).



The project focuses on security monitoring, detection engineering, network intrusion detection, vulnerability management, automated incident response, and incident investigation.



\## Infrastructure



| Component | Technology | IP Address |

|---|---|---|

| SOC Server | Ubuntu Server, Wazuh SIEM | 192.168.100.10 |

| Windows Endpoint | Windows 11, Sysmon | 192.168.100.1 |

| Linux Endpoint | Ubuntu 20.04, Auditd, Suricata | 192.168.100.20 |

| Security Testing | Kali Linux, WSL 2 | Windows host network |



Virtualization: Oracle VirtualBox



Lab network: 192.168.100.0/24



\## Technology Stack



\- Wazuh SIEM 4.14.11

\- Suricata IDS 8.0.8

\- Microsoft Sysmon

\- Linux Auditd

\- File Integrity Monitoring (FIM)

\- Security Configuration Assessment (SCA)

\- CIS Benchmarks

\- MITRE ATT\&CK

\- Python

\- Bash and PowerShell

\- UFW and iptables

\- Git and GitHub



\## Implemented Security Capabilities



\### Endpoint Security



\- Centralized Windows and Linux event collection.

\- Windows process monitoring using Sysmon.

\- Linux security auditing using Auditd.

\- Real-time file integrity monitoring.

\- SSH authentication monitoring.



\### Detection Engineering



Developed custom Wazuh detection rules:



| Rule ID | Detection | Level |

|---|---|---|

| 100002 | Multiple SSH authentication failures | 10 |

| 100003 | Possible SSH brute-force activity | 12 |

| 100004 | Threat intelligence IOC matching | 10 |

| 100005 | Automated firewall response test | 12 |



\### Network Security



\- Deployed Suricata IDS.

\- Integrated Suricata EVE JSON logs with Wazuh.

\- Configured custom ICMP detection signature (SID 1000001).

\- Validated network alert delivery to the SIEM.



\### Vulnerability Management



\- Identified vulnerable software using Wazuh.

\- Removed an outdated Firefox installation.

\- Reduced reported vulnerability findings by 965 entries, including 203 critical findings.



\### Security Hardening



\- Configured UFW firewall.

\- Restricted SSH access to the lab network.

\- Performed CIS security configuration assessments.

\- Improved the Linux CIS compliance score from 44% to 45%.



\### Threat Intelligence



\- Created a custom CDB list of synthetic indicators.

\- Developed IOC matching rules.

\- Validated positive and negative detection scenarios using Wazuh Logtest.



\### Automated Incident Response



\- Developed a custom Python Active Response script.

\- Configured trusted IP exclusions.

\- Implemented a timed firewall response.

\- Validated add and delete response commands with a 60-second timeout.



\### SOC Dashboard



Created a custom security monitoring dashboard displaying:



\- Total security alerts.

\- High-severity alerts.

\- SSH authentication failures.

\- Suricata IDS alerts.

\- IOC matches.

\- File integrity alerts.

\- Security event timeline.

\- Alert severity distribution.



\### Incident Investigation



Conducted a controlled security simulation (INC-001) involving:



\- Network activity.

\- SSH authentication.

\- Elevated privilege usage.

\- File creation and modification.

\- Timeline reconstruction.

\- File hash analysis.

\- MITRE ATT\&CK mapping.

\- Incident classification.



\## Repository Structure



&#x20;   HomeSOC-Lab/

&#x20;   ├── architecture/

&#x20;   ├── documentation/

&#x20;   ├── detection-rules/

&#x20;   ├── suricata/

&#x20;   ├── active-response/

&#x20;   ├── threat-intelligence/

&#x20;   ├── incident-reports/

&#x20;   ├── screenshots/

&#x20;   ├── .gitignore

&#x20;   └── README.md



\## Practical Skills



\- SOC monitoring and alert triage

\- Security log analysis

\- Detection engineering

\- SIEM administration

\- Network traffic monitoring

\- Vulnerability assessment

\- Linux security hardening

\- Threat intelligence

\- Automated incident response

\- Incident investigation and reporting



\## Validation and Limitations



\- Rules 100002 and 100005 were validated in the operational SIEM.

\- Rules 100003 and 100004 were validated using Logtest; live-event validation remains pending.

\- Firewall response logs confirmed the add/delete lifecycle. The temporary DROP rule was not directly captured during enforcement.

\- Full backup restoration testing remains pending.

\- Incident evidence requires final source IP and file hash verification.

\- Suricata monitors the Linux endpoint interface rather than the entire laboratory network.



\## Disclaimer



This project was developed exclusively for educational purposes. All security tests were performed within an authorized personal laboratory environment.



No production systems or unauthorized external targets were involved.

