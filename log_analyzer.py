from collections import Counter
import re
import sys

LOG_FILE = "access.log"

total_requests = 0
not_found_count = 0

page_counter = Counter()
ip_counter = Counter()

def analyze_logs():
    global total_requests, not_found_count

    try:
        with open(LOG_FILE, "r") as file:
            for line in file:
                match = re.search(
                    r'^(\S+) \S+ \S+ \[.*?\] "([A-Z]+) (\S+) [^"]+" (\d{3})',
                    line
                )

                if not match:
                    continue

                ip_address = match.group(1)
                requested_page = match.group(3)
                status_code = int(match.group(4))

                total_requests += 1
                ip_counter[ip_address] += 1
                page_counter[requested_page] += 1

                if status_code == 404:
                    not_found_count += 1

    except FileNotFoundError:
        print(f"Error: Log file '{LOG_FILE}' not found.")
        return False

    return True

def display_report():
    print("\n" + "=" * 55)
    print("             APACHE / NGINX LOG ANALYSIS")
    print("=" * 55)

    print(f"\nTotal Requests: {total_requests}")
    print(f"404 Errors: {not_found_count}")

    print("\nMOST REQUESTED PAGES")
    print("-" * 55)

    for page, count in page_counter.most_common(5):
        print(f"{page}: {count} requests")

    print("\nTOP IP ADDRESSES")
    print("-" * 55)

    for ip, count in ip_counter.most_common(5):
        print(f"{ip}: {count} requests")

    print("\nLog analysis completed.")

def main():
    if analyze_logs():
        display_report()


if __name__ == "__main__":
    main()
