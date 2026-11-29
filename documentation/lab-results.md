\# HomeSOC Lab — Security Validation Results



\## LAB-001 — Endpoint Monitoring



\*\*Objective:\*\* Establish centralized security monitoring for Windows and Linux endpoints.



\*\*Technologies:\*\* Wazuh Agent, Sysmon, Auditd.



\*\*Result:\*\* Both endpoints successfully registered with Wazuh and delivered security events.



\*\*Status:\*\* Passed.



\## LAB-002 — File Integrity Monitoring



\*\*Objective:\*\* Detect unauthorized or unexpected file changes.



\*\*Monitored directory:\*\* /opt/homesoc/



\*\*Validated rules:\*\*



\- 554 — File creation.

\- 550 — File modification.

\- 553 — File deletion.

\- 80781 — Audit file write access.



\*\*Status:\*\* Passed.



\## LAB-003 — SSH Detection Engineering



\*\*Objective:\*\* Detect suspicious SSH authentication activity.



\*\*Custom rules:\*\*



\- 100002 — Multiple authentication failures.

\- 100003 — Possible SSH brute-force activity.



\*\*Result:\*\* Rule 100002 was validated in the operational SIEM. Rule 100003 passed Logtest.



\*\*Status:\*\* Partially validated.



\## LAB-004 — Network Intrusion Detection



\*\*Objective:\*\* Integrate Suricata IDS with Wazuh.



\*\*Configuration:\*\*



\- Monitoring interface: enp0s8.

\- Log format: EVE JSON.

\- Custom signature: SID 1000001.



\*\*Result:\*\* Controlled ICMP traffic generated Suricata alerts that were successfully displayed in Wazuh under rule 86601.



\*\*Status:\*\* Passed.



\## LAB-005 — Threat Intelligence



\*\*Objective:\*\* Implement custom IOC matching using CDB lists.



\*\*Test indicator:\*\* 192.0.2.100.



\*\*Custom rule:\*\* 100004.



\*\*Result:\*\* Positive and negative Logtest scenarios produced the expected results.



\*\*Status:\*\* Logtest passed; live-event validation pending.



\## LAB-006 — Python Active Response



\*\*Objective:\*\* Automatically execute a custom response script.



\*\*Trigger:\*\* Rule 100002.



\*\*Script:\*\* homesoc-response.py.



\*\*Result:\*\* Wazuh automatically executed the Python script on LINUX-TARGET and recorded the response in active-responses.log.



\*\*Status:\*\* Passed.



\## LAB-007 — Automated Firewall Response



\*\*Objective:\*\* Validate timed firewall response automation.



\*\*Trigger:\*\* Rule 100005.



\*\*Response:\*\* firewall-drop.



\*\*Configured timeout:\*\* 60 seconds.



\*\*Result:\*\* Add and delete commands were recorded approximately 61 seconds apart. No residual test IP rule was found afterward.



\*\*Status:\*\* Response lifecycle validated. Direct observation of the temporary DROP rule remains pending.



\## LAB-008 — Backup and Recovery



\*\*Objective:\*\* Preserve laboratory configurations and recovery points.



\*\*Implemented measures:\*\*



\- Configuration archives.

\- SHA-256 integrity checks.

\- Dashboard export.

\- VirtualBox snapshots.

\- Separation of confidential backups from public portfolio files.



\*\*Status:\*\* Backup creation reported complete; full restoration testing pending.



\## Additional Security Improvements



\### Vulnerability Management



\- Reported Linux vulnerability findings before remediation: 22,139.

\- Reported Linux vulnerability findings after remediation: 21,174.

\- Reduction: 965 findings.

\- Reduction in dashboard critical findings: 203.



\### Security Configuration Assessment



| Metric | Before | After |

|---|---|---|

| CIS score | 44% | 45% |

| Passed checks | 88 | 90 |

| Failed checks | 110 | 108 |

| Not applicable | 12 | 12 |



\### SOC Dashboard



Implemented a centralized dashboard containing security alert counters, SSH authentication failures, IDS alerts, IOC matches, file integrity alerts, event timelines, and alert severity distribution.



\## Overall Conclusion



The HomeSOC laboratory demonstrates practical implementation of core SOC monitoring, detection engineering, vulnerability management, security hardening, automated response, and incident investigation workflows.

