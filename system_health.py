import os
import shutil
import time 
import subprocess
from datetime import datetime

#Thresholds
CPU_THRESHOLD=80
MEMORY_THRESHOLD = 80 
DISK_THRESHOLD = 80

def get_cpu_usage():
    """Calculate CPU usage using /proc/stat."""
    def read_cpu():
        with open("/proc/stat","r") as file:
            values = list(map(int, file.readline().split()[1:]))
        idle = values[3]
        total = sum(values)
        return idle, total 
    idle1,total1 = read_cpu()
    time.sleep(1)
    idle2, total2 = read_cpu()

    total_difference = total2 - total1
    idle_difference = idle2 - idle1

    if total_difference == 0:
        return 0.0
    return  (1 - idle_difference / total_difference) * 100

def get_memory_usage():
    """Calculate memory usage from  /proc/meminfo."""
    memory = {}
    with open("/proc/meminfo", "r") as file:
        for line in file:
            key, value = line.split(":")
            memory[key] = int(value.strip().split()[0])
    total_memory = memory["MemTotal"]
    available_memory = memory["MemAvailable"]

    used_memory = total_memory - available_memory 
    
    return (used_memory / total_memory) * 100

def get_disk_usage():
    """Calculate disk usage of the root filesystem."""
    disk = shutil.disk_usage("/")

    used_percentage = (disk.used/ disk.total) * 100

    return used_percentage

def get_running_processes():
    """Get the top 10 processes using the most CPU."""
    result = subprocess.run(
        ["ps", "-eo", "pid,comm,%cpu,%mem", "--sort=-%cpu"],
        capture_output=True,
        text=True,
        check=True
    )

    return result.stdout.splitlines()[:11]

def main():
    print("=" * 55)
    print("        SYSTEM HEALTH MONITORING REPORT")
    print("=" * 55)
    print("Time:", datetime.now().strftime("%Y-%m-%d  %H:%M:%S"))
 
    cpu = get_cpu_usage()
    memory = get_memory_usage()
    disk = get_disk_usage()


    print("\n SYSTEM RESOURCE USAGE")
    print("-" * 55)

    print(f"CPU Usage:      {cpu:.2f}%")
    print(f"Memory Usage :  {memory:.2f}%")
    print(f"Disk Usage:     {disk:.2f}%")

    print("\nHEALTH ALERTS")
    print("-" * 55)

    if cpu > CPU_THRESHOLD:
        print("ALERT: CPU usage is above {CPU_THRESHOLD}%!")
    else:
        print("CPU: Normal")
    if memory > MEMORY_THRESHOLD:
        print("ALERT: Memory usage is above {MEMORY_THRESHOLD}%!")
    else:
        print("Memory: Normal")
    if disk > DISK_THRESHOLD:
        print("ALERT: Disk usage is above {DISK_THRESHOLD}%!")
    else:
        print("Disk: Normal")
    
    print("\nTOP RUNNING PROCESSES")
    print("-" * 55)

    for process in get_running_processes():
        print(process)
    print("\nMonitoring completed.")


if __name__ == "__main__":
    main()
