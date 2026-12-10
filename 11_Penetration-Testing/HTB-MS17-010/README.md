# Practical Penetration Testing Report
## MS17-010 — EternalRomance Exploitation Lab

**Project:** CyberShield Security Solutions  
**Lab Platform:** Hack The Box Academy  
**Assessment Type:** Authorized Windows penetration-testing exercise  
**Tool:** Metasploit Framework 6.5.3  
**Target OS:** Windows Server 2016 Standard (Build 14393, x64)  
**Target Service:** SMB — TCP 445

### 1. Objective

Assess an assigned Windows training target for the MS17-010 SMB vulnerability, validate its exposure, and demonstrate the security impact using the EternalRomance-capable Metasploit module.

### 2. Tools Used

- Kali Linux
- Metasploit Framework 6.5.3
- Nmap
- OpenVPN
- Meterpreter
- Windows Command Prompt

### 3. Assessment Methodology

**Step 1: VPN connectivity**

Established a connection to the authorized Hack The Box Academy environment.

**Step 2: Service discovery**

Identified TCP port 445 as open on the assigned target.

**Step 3: Vulnerability assessment**

Used Nmap's `smb-vuln-ms17-010` script to identify exposure to MS17-010.

**Step 4: Metasploit module selection**

Selected:

`exploit/windows/smb/ms17_010_psexec`

This module supports the EternalRomance, EternalSynergy and EternalChampion exploit techniques.

**Step 5: Exploitation validation**

Configured the assigned target and reverse TCP callback settings. Metasploit's vulnerability check reported that the target was vulnerable.

**Step 6: Successful exploitation**

The module reported:

`SYSTEM session obtained!`

A Meterpreter session was successfully established.

**Step 7: Privilege verification**

Used Windows `whoami` to confirm:

`NT AUTHORITY\SYSTEM`

**Step 8: Lab objective completion**

Successfully located and retrieved the requested flag from the Administrator desktop.

### 4. Key Findings

| Finding | Result |
|---|---|
| SMB service | TCP 445 open |
| Vulnerability | MS17-010 |
| Target OS | Windows Server 2016 Standard |
| Architecture | x64 |
| Exploit module | ms17_010_psexec |
| Exploitation | Successful |
| Session | Meterpreter |
| Privilege level | NT AUTHORITY\SYSTEM |
| Lab objective | Completed |

### 5. Security Impact

The successful exploitation demonstrated that an unpatched SMB service could permit remote code execution and full compromise of the affected Windows system.

SYSTEM-level access represents a critical security impact because it grants extensive control over the operating system.

### 6. Recommendations

1. Apply the relevant Microsoft security updates.
2. Disable SMBv1 where it is not required.
3. Restrict TCP port 445 to trusted networks.
4. Monitor SMB traffic for suspicious activity.
5. Implement network segmentation.
6. Maintain regular vulnerability assessments and patch-management procedures.

### 7. Learning Outcomes

This exercise strengthened practical understanding of:

- SMB service enumeration.
- MS17-010 vulnerability assessment.
- Metasploit module selection and configuration.
- Reverse TCP sessions.
- Meterpreter fundamentals.
- Windows privilege verification.
- Windows CMD navigation.
- Penetration-testing evidence documentation.

### 8. Authorization and Scope

This exercise was conducted exclusively against an assigned Hack The Box Academy training target. No production systems or third-party infrastructure were assessed.

### 9. Evidence

Supporting evidence should include:

- Nmap SMB vulnerability scan output.
- Metasploit vulnerability check output.
- Successful Meterpreter session output.
- Windows `whoami` output.

Sensitive session information, credentials and the actual HTB flag are excluded from this public report.

**Status:** Successfully completed.

**Prepared by:** CyberShield Security Solutions  
**Classification:** Training and Portfolio Documentation
