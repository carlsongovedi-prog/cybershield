# HTB Academy – SQL Injection Fundamentals

## Lab: Webshell Access and Flag Discovery

**Project:** CyberShield Security Solutions
**Category:** Web Application Security
**Platform:** Hack The Box Academy
**Lab status:** Completed
**Environment:** Authorized HTB training environment

---

### 1. Objective

Demonstrate how a SQL injection vulnerability can potentially be leveraged to gain webshell access to a vulnerable web application and execute commands on the underlying server to locate a challenge flag.

### 2. Concepts learned

- SQL injection exploitation.
- Web application security weaknesses.
- Webshell functionality.
- Server-side command execution.
- Linux filesystem navigation.
- Flag discovery.
- Post-exploitation security considerations.

### 3. Methodology

**Phase 1: Identify the vulnerability**

- Investigated the application's SQL injection point.
- Explored the application's database interaction.
- Identified the exploitation opportunity provided by the vulnerable application.

**Phase 2: Webshell access**

- Used the authorized lab exploitation process to obtain webshell functionality.
- Accessed the webshell through the training environment.
- Established the available command-execution capabilities.

**Phase 3: Server investigation**

- Examined the accessible server environment.
- Investigated filesystem locations.
- Identified the challenge flag location.

**Phase 4: Flag retrieval**

- Accessed the identified flag file.
- Retrieved the flag.
- Confirmed successful completion of the exercise.

### 4. Technical evidence

Complete these fields using the actual lab session.

| Evidence                  | Recorded value                    |
| ------------------------- | --------------------------------- |
| SQL injection entry point | http\://targetip\:port/search.php |
| Webshell location         | http\://targetip\:port/shell.php  |
| Execution method          | Writing Files                     |
| Server user               | [Add result, if known]            |
| Flag location             | http\://targetip\:port/win.php    |
| Flag retrieved            | Yes                               |
| Completion status         | Successful                        |

### 5. Security implications

An SQL injection vulnerability can have consequences beyond unauthorized database access.

Depending on the database configuration, application permissions, and server environment, exploitation may potentially lead to:

- Unauthorized file creation or modification.
- Webshell deployment.
- Remote command execution.
- Unauthorized access to server files.
- Exposure of sensitive application data.
- Further compromise of the hosting environment.

### 6. Recommended security controls

1. Use parameterized SQL queries and prepared statements.
2. Apply strict input validation.
3. Restrict database account privileges.
4. Disable unnecessary database file operations.
5. Configure web server directories to prevent script execution in upload locations.
6. Apply least-privilege operating system permissions.
7. Monitor suspicious file creation and command execution.
8. Maintain security logs and investigate unusual application activity.

### 7. Lessons learned

This exercise demonstrated that SQL injection can become a server-level security problem when additional weaknesses and excessive privileges are present.

It also reinforced the importance of understanding the relationship between database security, application security, filesystem permissions, and operating system security.

### 8. Portfolio classification

- **Skill area:** Web Application Penetration Testing
- **Technique:** SQL Injection
- **Additional technique:** Webshell-based command execution
- **Difficulty:** HTB Academy training exercise
- **Status:** Completed
- **Authorization:** Hack The Box Academy lab only

### 9. Evidence and references

Attach:

- Screenshot of the vulnerable application.
- Screenshot showing successful webshell access.
- Screenshot showing successful flag retrieval (redact the flag value before public sharing).
- Personal notes documenting the actual exploitation process.

**Ethical statement:** All testing was performed within an authorized Hack The Box Academy training environment. These techniques must only be used against systems for which explicit authorization has been granted.

---

**CyberShield Security Solutions**
Practical Cybersecurity Training Portfolio

