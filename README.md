
# Automated Windows Failed Login Monitoring Using Python

## Project Information

- Student: Juan A. Pinero
- University: National University
- Course: CYB333 - Security Automation
- Project Type: Individual Project
- Programming Language: Python

## Project Overview

This project was developed to automate the detection of failed login attempts on a Windows computer. The program reads Windows Security Event Logs and identifies Event ID 4625, which represents a failed login attempt.

The program generates a security alert when five failed login attempts associated with the same account are detected within five minutes. It also automatically creates a security report for further review.

## Project Objectives

- Automate Windows failed login detection.
- Identify potentially suspicious login activity.
- Reduce manual security log analysis.
- Generate automated security alerts.
- Create security reports using Python.

## Program Features

- Windows Security Event Log collection.
- Event ID 4625 detection.
- Username and timestamp extraction.
- Five-minute monitoring window.
- Failed login threshold of five attempts.
- Automated security alerts.
- Automated text report generation.
- Simulated and actual Windows log analysis.
- Basic error handling.

## System Requirements

- Windows operating system.
- Python 3.14.6 (version used for testing).
- Administrator permissions for actual log analysis.
- Visual Studio Code or another text editor.
- Windows Event Viewer.

No additional Python packages or API keys are required.

## Python Modules

The program uses the following built-in Python modules:

- datetime: Manages timestamps and time windows.
- sys: Redirects output to the security report.
- subprocess: Executes Windows log retrieval commands.
- xml.etree.ElementTree: Parses Windows event records.
- argparse: Allows users to select the operating mode.

## Installation Instructions

1. Download or clone this GitHub repository.
2. Install Python if it is not already installed.
3. Open Command Prompt.
4. Navigate to the project directory.

## Running the Program

### Simulation Mode

Run the following command:

    python failed_login_monitor.py

This mode generates five simulated failed login events to test the security alert system.

### Actual Windows Log Analysis

Open Command Prompt as Administrator and run:

    python failed_login_monitor.py --live

This mode retrieves and analyzes up to 100 of the most recent failed login events recorded in Windows Security logs.

## Security Alert Settings

Failed login threshold: 5 attempts.

Monitoring time window: 5 minutes.

These settings can be modified in the Python source code.

## Automated Security Report

The program automatically creates a file named:

    security_report.txt

The report contains failed login events, timestamps, account information, and any generated security alerts.

The report is overwritten each time the program runs. Save a separate copy if previous results need to be preserved.

## Testing Results

### Simulation Test

- Failed login events detected: 5
- Security alerts generated: 1
- Security report generated: Yes
- Test result: Passed

### Actual Windows Security Log Test

- Failed login events detected: 2
- Security alerts generated: 0
- Security report generated: Yes
- Test result: Passed

No alert was generated during the actual Windows log test because the number of failed login attempts was below the configured threshold.

## Use of Artificial Intelligence

ChatGPT was used to assist with Python code development, code explanations, troubleshooting, testing procedures, and project documentation.

The program was implemented and tested on a personal Windows computer.

## Project Limitations

- The program performs a one-time scan rather than continuous monitoring.
- Actual Windows log analysis requires sufficient permissions.
- Log collection is limited to 100 matching events per scan.
- Events without account names are grouped as Unknown.
- Security alerts indicate potentially suspicious activity, not confirmed attacks.

## Future Improvements

- Continuous security log monitoring.
- Email notifications.
- Improved account identification.
- Additional Windows security event detection.
- Graphical security dashboard.
- Historical report storage.

## Security and Privacy

This project is intended for educational and defensive cybersecurity purposes.

The program does not modify or delete Windows Security logs. Actual security reports and private system information should not be uploaded to a public repository.

## Conclusion

This project demonstrates how Python can automate Windows security log analysis, detect repeated failed login attempts, generate security alerts, and create reports to support cybersecurity monitoring.
