from datetime import datetime, timedelta
import sys
import subprocess
import xml.etree.ElementTree as ET
import argparse
# Security alert settings
FAILED_LOGIN_THRESHOLD = 5
TIME_WINDOW_MINUTES = 5


def get_windows_events():
    """Retrieve failed login events from Windows."""

    command = [
        "wevtutil", "qe", "Security",
        "/q:*[System[(EventID=4625)]]",
        "/f:xml", "/rd:true", "/c:100"
    ]

    result = subprocess.check_output(command)
    root = ET.fromstring(b"<Events>" + result + b"</Events>")

    namespace = {
        "e": "http://schemas.microsoft.com/win/2004/08/events/event"
    }

    events = []

    for event in root.findall("e:Event", namespace):
        system = event.find("e:System", namespace)
        event_data = event.find("e:EventData", namespace)

        timestamp = system.find(
            "e:TimeCreated", namespace
        ).get("SystemTime")

        username = "Unknown"

        if event_data is not None:
            for data in event_data:
                if data.get("Name") == "TargetUserName":
                    username = data.text or "Unknown"

        if username == "-":
            username = "Unknown"

        events.append({
            "event_id": 4625,
            "username": username,
            "time": datetime.fromisoformat(
                timestamp.replace("Z", "+00:00")
            ).astimezone()
        })

    return events



def analyze_failed_logins(events):
	"""Identify repeated failed login attempts."""

	failed_logins = {}

	for event in sorted(events, key=lambda e: e["time"]):
		# Windows Event ID 4625 means failed login
		if event["event_id"] == 4625:
			username = event["username"]
			timestamp = event["time"]

			if username not in failed_logins:
				failed_logins[username] = []

			recent = failed_logins[username]

			# Remove events outside the five-minute window
			recent[:] = [
				t for t in recent
				if timestamp - t <= timedelta(minutes=TIME_WINDOW_MINUTES)
			]

			recent.append(timestamp)

			print(f"Failed login detected: {username}")
			print(f"Time: {timestamp}")

			# Generate an alert when the threshold is reached
			if len(recent) == FAILED_LOGIN_THRESHOLD:
				print("[ALERT] Suspicious login activity!")
				print(f"Account: {username}")
				print(f"Failed attempts: {len(recent)}")
				print("-" * 40)



	"""Run a controlled test using simulated login events."""

def main():
    """Run simulated or actual Windows security analysis."""

    parser = argparse.ArgumentParser(
        description="Windows Failed Login Monitor"
    )

    parser.add_argument(
        "--live",
        action="store_true",
        help="Analyze actual Windows Security logs"
    )

    args = parser.parse_args()

    print("=" * 45)
    print("CYB333 - WINDOWS FAILED LOGIN MONITOR")
    print("Author: Juan A. Pinero")
    print("=" * 45)

    if args.live:
        print("Mode: Actual Windows Security logs")

        try:
            events = get_windows_events()

        except (subprocess.CalledProcessError,
                ET.ParseError, OSError, ValueError) as error:
            print(f"Error retrieving Windows logs: {error}")
            sys.exit(1)

    else:
        print("Mode: Simulated security events")

        start_time = datetime.now() - timedelta(minutes=2)

        events = [
            {
                "event_id": 4625,
                "username": "TestUser",
                "time": start_time + timedelta(seconds=i * 30)
            }
            for i in range(5)
        ]

    print(f"\nTotal failed login events: {len(events)}")
    print("-" * 45)

    if events:
        analyze_failed_logins(events)
    else:
        print("No failed login events found.")

    print("\nSecurity monitoring completed.")






class ReportWriter:
    """Display results and save them to a security report."""

    def __init__(self, terminal, report):
        self.terminal = terminal
        self.report = report

    def write(self, message):
        self.terminal.write(message)
        self.report.write(message)

    def flush(self):
        self.terminal.flush()
        self.report.flush()

if __name__ == "__main__":
    original_output = sys.stdout

    with open("security_report.txt", "w",
              encoding="utf-8") as report:

        sys.stdout = ReportWriter(original_output, report)

        try:
            main()
        finally:
            sys.stdout = original_output

    print("Security report saved successfully.")	
