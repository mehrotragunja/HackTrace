# HackTrace

HackTrace is a beginner-friendly networking and cybersecurity learning application built with Python, Tkinter, and Bash.

## Features

- Username-entry screen (a simple entry screen, not secure authentication)
- Networking fundamentals lesson
- Five-question networking quiz
- Score-based progression (60/100 required to unlock the CTF challenge)
- Bash-based answer validation
- Introductory CTF flag validation

## Technology

- Python 3
- Tkinter
- Bash
- Python subprocess module

## Project structure

```text
HackTrace/
├── HACKTRACE.py
├── README.md
├── .gitignore
├── quiz/
│   ├── q1.sh
│   ├── q2.sh
│   ├── q3.sh
│   ├── q4.sh
│   └── q5.sh
└── ctf/
    └── challenge1.sh
```

## Requirements

- Python 3
- Tkinter
- Bash available as `bash` on your system PATH

On Windows, use Git Bash or WSL and make sure `bash` is available in PATH. On Linux or macOS, use the system Bash.

## Run

From the project directory:

```bash
python HACKTRACE.py
```

## Quiz answer key (for local testing)

1. Internet Protocol
2. Router
3. `ifconfig`, `ip`, `ip addr`, or `ip address`
4. Network Layer, Layer 3, or `3`
5. DNS or Domain Name System

## Demonstration CTF flag

The included starter challenge accepts:

```text
HT{network_trace_found}
```

This is a starter demonstration value created to make the supplied application workflow testable. Replace it with your original intended flag if you have one.

## Scope and security notes

- The username screen does not authenticate a user or store accounts.
- This educational app does not perform live packet capture, malware detection, or digital evidence acquisition.
- The application invokes known local Bash scripts using fixed paths and passes user input as a separate argument. Do not use `shell=True` or concatenate user input into shell commands.
- Do not commit passwords, API tokens, private keys, or confidential datasets.

## Author

Gunja Mehrotra  
GitHub: https://github.com/mehrotragunja
