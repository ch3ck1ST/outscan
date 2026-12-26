#!/usr/bin/env python3

import argparse
import concurrent.futures as cf
import csv
import json
import socket
import time

VERSION = "1.0.0"
GREEN, DIM, RESET = "\033[92m", "\033[2m", "\033[0m"
LOGO = f"""{GREEN}  ___  _   _ _____ ____   ____    _    _   _
 / _ \\| | | |_   _/ ___| / ___|  / \\  | \\ | |
| | | | | | | | | \\___ \\| |     / _ \\ |  \\| |
| |_| | |_| | | |  ___) | |___ / ___ \\| |\\  |
 \\___/ \\___/  |_| |____/ \\____/_/   \\_\\_| \\_|
{DIM}outscan {VERSION} — authorized pentest utility{RESET}"""

PORTS_DB = {21:"FTP", 22:"SSH", 23:"TELNET", 25:"SMTP",  53:"DNS",
            80:"HTTP", 110:"POP3", 111:"RPC", 135:"MRPC", 139:"NETBIOS",
            143:"IMAP", 443:"HTTPS", 445:"SMB", 587:"SMTP", 993:"IMAPS",
            995:"POP3s", 1433:"MSSQL", 1521:"ORACLE", 2049:"NFS", 3306:"MYSQL", 3389:"RDP",
            5432:"POSTGRESQL", 5900:"VNC", 6379:"REDIS", 8080:"HTTP-PROXY",
            8443:"HTTPS-ALT", 27017:"MONGODB"}

PROBES = {80: b"HEAD / HTTP/1.0\r\n\r\n", 8080: b"HEAD / HTTP/1.0\r\n\r\n"}

def main():
    print(LOGO)

if __name__ == "__main__":
    main()