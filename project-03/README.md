# Project 3: Keylogger Incident Investigation

### Summary
Investigated a Windows workstation flagged for unexplained activity in a simulated lab environment. I found a Python keylogger disguised as a system file, traced how it survived a reboot, and confirmed that captured keystrokes were being emailed out through the organization's own mail server.

This was a class lab for an information security seminar at Bunker Hill Community College. The company, users, and systems are fictional.

### Tools Used
* **Process analysis:** Sysinternals Process Explorer
* **Network analysis:** Wireshark, nslookup
* **Host evidence:** Registry Editor, Task Scheduler, Event Viewer, Prefetch, File Explorer
* **Framework:** NIST SP 800-61 Rev. 2 (incident analysis guidance)

### Investigation

**1. Identification**
* Process Explorer showed `pythonw.exe` running under `explorer.exe` with no visible window.
* Its command line pointed to a hidden `.pyw` script inside `C:\Windows\System32`, which is not a normal place for a Python script.

**2. Script Analysis**
* The script was plain text, so I read it directly. Its own header identified it as a publicly available keylogger.
* The configuration showed that it saved keystrokes to a local file and emailed them to a mailbox on the same company domain.

**3. Network Analysis**
* Confirmed with nslookup that the mail server was a real internal host and not a DNS redirect.
* Followed the TCP stream in Wireshark and saw the workstation connect to the mail server and switch to an encrypted session.

**4. Persistence**
* Process Explorer listed the autostart location as "n/a", so I checked the registry by hand.
* Found an entry in the current user's Run key that launched the script at every logon.
* Ruled out Task Scheduler and the Startup folder.

**5. Impact**
* Recovered the local keystroke log and found a matching log in the destination mailbox. This proved the data had left the workstation.
* Windows Defender had no detections on record.

**6. Origin**
* The Security event log showed a local, interactive Administrator logon about 28 minutes before the script appeared.
* A Python build folder from the day before contained the same keystroke capture and email components the keylogger relied on.
* The evidence pointed to local deployment by someone with access to the machine, not a remote attack. It did not prove who was responsible.

### Recommendations
* Rotate every credential that may have been typed on the workstation.
* Check other workstations for the same Run key entry and file.
* Watch for unusual SMTP traffic from workstations to the internal mail server.
* Enable process creation auditing on administrative workstations.
* Strengthen endpoint protection so known malware like this is detected.

### What I Learned
* A tool reporting "n/a" does not mean nothing is there. Checking the registry by hand is what found the persistence.
* Data theft can hide in normal traffic. This keylogger never contacted an outside server.
* Logging decides how much you can prove. Without process creation auditing, I could not confirm what wrote the file to disk.

### Full Report
* 📄 **[Keylogger Incident Analysis Report (PDF)](./Keylogger_Incident_Analysis_Report.pdf)**: the complete investigation with screenshots. The lab password in Figure 5 is covered.
