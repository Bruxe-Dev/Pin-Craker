import win32evtlog  # Windows Event Log
import psutil  # Process monitoring


class SecurityMonitor:
    """
    This is like a security camera for your computer
    Defenders use this to detect attacks
    """

    def __init__(self):
        self.suspicious_events = []

    def monitor_usb_insertion(self):
        """
        Detects when USB devices are plugged in

        Windows Event IDs:
        20001: USB device plugged in
        20003: USB device removed
        41: System started (could be USB boot)
        """

        # Check Windows Event Log
        hand = win32evtlog.OpenEventLog(None, "System")
        flags = win32evtlog.EVENTLOG_BACKWARDS_READ
        total = win32evtlog.GetNumberOfEventLogRecords(hand)

        events = win32evtlog.ReadEventLog(hand, flags, 0)

        for event in events:
            # Check for USB insertion events
            if event.EventID in [20001, 20003]:
                print(f"ALERT: USB activity detected at {event.TimeGenerated}")
                self.suspicious_events.append({
                    'type': 'USB',
                    'time': event.TimeGenerated,
                    'event_id': event.EventID
                })

    def monitor_failed_logins(self):
        """
        Detects PIN brute force attempts

        Windows Event IDs:
        4625: Failed login
        4624: Successful login
        4776: Domain authentication
        """

        # This would be monitored by Active Directory
        # or local security policy

        failed_attempts = []

        # In a real environment, this would watch for:
        # 1. Multiple failed logins in short time
        # 2. Failed logins from same IP
        # 3. Failed logins at unusual hours

        # Detecting a pattern
        if len(failed_attempts) > 5:
            print("ALERT: Brute force attempt detected!")

    def detect_automation_behavior(self):
        """
        Detects automated typing patterns

        Signs of automation:
        1. Perfect timing between keystrokes
        2. No mouse movement during typing
        3. Consistent typing speed
        4. No correction of typos
        """

        # Real users have:
        # - Variable typing speed
        # - Mouse movements
        # - Backspaces/typos
        # - Natural pauses

        # This is behavioral analysis
        print("Monitoring for automated behavior...")

        # In practice, this would collect:
        # - Keystroke timing
        # - Mouse movements
        # - Application focus changes