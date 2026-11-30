# CyberShield Network Security Assessment

**Assessment ID:** CSS-NET-001
**Assessment Type:** Network Security Assessment
**Environment:** Kali Linux on WSL
**Target:** 127.0.0.1
**Application:** CyberShield Flask Training Application
**Port:** TCP 5001

## 1. Executive Summary

A controlled network security assessment was conducted against the CyberShield local training environment.

The assessment involved network interface identification, routing analysis, service discovery using Nmap and packet inspection using Tcpdump.

The Flask application was successfully identified on TCP port 5001. Network traffic was captured and analysed, confirming successful TCP connection establishment and HTTP communication.

## 2. Assessment Scope

Testing was restricted to the local Kali training environment.

Target:
- IP address: 127.0.0.1
- TCP port: 5001
- Service: Flask / Werkzeug

No external systems or third-party devices were scanned.

## 3. Network Configuration

Network interface observations:

| Interface | IP address | Description |
|---|---|---|
| lo | 127.0.0.1 | Loopback |
| eth0 | 172.19.238.124/20 | WSL virtual Ethernet |

Default gateway: 172.19.224.1

## 4. Listening Service Identification

Command:

`ss -lntup`

Finding:

A Python process was listening on:

`127.0.0.1:5001`

The service was bound to the loopback interface.

## 5. Nmap Assessment

Command:

`nmap -sT -sV -p 5001 127.0.0.1`

Result:

- Host: Up
- Port: 5001/tcp
- State: Open
- Service: HTTP
- Identification: Werkzeug httpd 3.1.9
- Runtime: Python 3.14.7

The application was reachable from the local environment.

## 6. Packet Capture Analysis

Tool: Tcpdump

Command:

`sudo tcpdump -i lo -nn -A -s0 -c 12 'tcp port 5001'`

Results:

- Packets captured: 12
- Packets received by filter: 24
- Packets dropped by kernel: 0
- TCP handshake observed.
- HTTP GET request observed.
- HTTP 200 OK response observed.
- TCP connection termination observed.

Captured request:

`GET / HTTP/1.1`

Captured response:

`HTTP/1.1 200 OK`

Response body:

`CyberShield demo is running`

## 7. Security Observations

### Observation 1: Service exposure

The Flask application was listening on TCP port 5001.

The service was bound to 127.0.0.1 rather than all network interfaces, limiting its reachability to the local environment.

### Observation 2: Technology disclosure

The HTTP response identified:

`Werkzeug/3.1.9 Python/3.14.7`

Exposing software versions can provide useful reconnaissance information.

Recommendation: Minimize unnecessary server identification headers.

### Observation 3: Unencrypted HTTP

The HTTP request, response headers and response body were readable in the packet capture.

Recommendation: Use HTTPS with properly configured TLS for applications handling sensitive information.

## 8. Limitations

This was a limited, local assessment.

Only TCP port 5001 was examined. The results do not represent a comprehensive network security audit or establish the security of other network devices.

## 9. Recommendations

1. Use a production WSGI server for deployed Flask applications.
2. Configure HTTPS and TLS for sensitive communications.
3. Minimize unnecessary technology disclosure.
4. Bind development services to localhost unless broader access is explicitly required.
5. Conduct regular authorized service discovery and security assessments.
6. Maintain evidence and document assessment limitations.

## 10. Conclusion

The assessment successfully identified a local HTTP service using Nmap and captured its TCP and HTTP communication using Tcpdump.

The exercise demonstrated practical network reconnaissance, service identification, packet inspection and security evidence documentation.

**Assessment status:** Initial network assessment completed.

**Prepared by:** CyberShield Security Solutions
