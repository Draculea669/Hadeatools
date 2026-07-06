import subprocess

WINDOWS_TOOLS = {
    "Command Prompt": "cmd",
    "PowerShell": "powershell",
    "Registry Editor": "regedit",
    "System Configuration": "msconfig",
    "Device Manager": "devmgmt.msc",
    "Disk Management": "diskmgmt.msc",
    "Services": "services.msc",
    "Group Policy Editor": "gpedit.msc",
}


def open_tool(name: str) -> bool:
    command = WINDOWS_TOOLS.get(name)
    if not command:
        return False
    subprocess.Popen(command, shell=True)
    return True
