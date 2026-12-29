# Domain 3 — Emerging Technologies

Week 1 report topic: computing fundamentals, operating systems, Linux/file systems, and digital safety. This folder provides a concise learning log and safe command-line practice. No optional daily activity is claimed as completed.

## Learning notes
- **Hardware vs software:** CPU executes instructions; RAM is volatile working memory; storage retains data; input/output devices communicate with the user or environment.
- **Operating system:** manages processes, memory, devices, files, permissions, and provides user/application interfaces.
- **Linux basics:** commands are case-sensitive; paths may be absolute (start with `/`) or relative; `~` is the home directory.
- **File system:** organizes data as directories and files. Use least-privilege permissions and avoid running unknown scripts with administrator privileges.
- **Digital safety:** use unique passwords and a password manager, enable MFA, update software, verify links and senders, back up important data, and never disclose one-time codes or secrets.

## Safe terminal practice
Run these read-only or local-directory commands in a terminal:
```bash
pwd
ls -la
mkdir -p practice-folder
cd practice-folder
touch notes.txt
printf 'Linux practice\n' > notes.txt
cat notes.txt
cd ..
```
On Windows PowerShell, equivalents include `Get-Location`, `Get-ChildItem`, `New-Item`, and `Get-Content`.

## Self-check
1. Which memory loses its contents when power is off? **RAM**
2. What is the Linux home-directory shortcut? **~**
3. Why avoid unknown commands run with sudo/admin? **They can make system-wide changes or expose data.**
4. What is MFA? **An additional verification factor beyond a password.**
5. What should you do with a suspicious attachment? **Do not open it; verify the sender and report/delete it using your organization's process.**

Assessment answers are learning material only; use actual assessed results and genuine evidence in any formal report.
