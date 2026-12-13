VirtualWorks Cyber Security internship
Task 2: Port Status Checker
============================================================

A port reference, a permission note, a test plan and a skeleton.

WHAT IS INSIDE
--------------
- permission_and_ethics.md
    Why permission matters (India's IT Act), the two targets you may use, and what your
    README note should cover.
- port_checker_skeleton.py
    A starting point: input parsing for a port or a range (at most 100 ports) and a
    check_port() function to complete.
- port_reference.md
    Common TCP ports and what usually listens on them, plus what Open, Closed and filtered
    mean.
- test_plan.md
    Step-by-step tests: a local web server on port 8000 (open, then closed), a wrong host
    name, bad port input and a range.

USEFUL LINKS
------------
- Nmap: scanme.nmap.org: http://scanme.nmap.org/
    The practice host and its usage rules
- Python socket module: https://docs.python.org/3/library/socket.html

HOW TO USE THESE FILES
----------------------
1. Read permission_and_ethics.md first.
2. Complete port_checker_skeleton.py with socket and connect_ex.
3. Run every test in test_plan.md and copy the output into your README.
4. Write your own note on ports 22, 80 and 443 (port_reference.md helps).

GOOD TO KNOW
------------
- Test only systems and accounts you own or have written permission to test.
- scanme.nmap.org is provided by the Nmap project for occasional practice scans: a few scans
  a day, not hundreds.

These files were made by VirtualWorks for internship practice. You may use them in this
task and show your finished work in your portfolio.
