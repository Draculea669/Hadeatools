import json
import os
import platform
import socket
import subprocess
from datetime import datetime
from pathlib import Path

try:
    import psutil
except ImportError:
    psutil = None


def run_command(command: str) -> str:
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=15)
        return result.stdout.strip() or result.stderr.strip()
    except Exception as exc:
        return f"Error: {exc}"


def get_system_info() -> dict:
    info = {
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "computer_name": os.environ.get("COMPUTERNAME", socket.gethostname()),
        "hostname": socket.gethostname(),
        "user": os.environ.get("USERNAME", "Unknown"),
        "domain": os.environ.get("USERDOMAIN", "Unknown"),
        "os": platform.platform(),
        "windows_version": platform.version(),
        "architecture": platform.machine(),
        "processor": platform.processor(),
    }

    if psutil:
        info["ram_gb"] = round(psutil.virtual_memory().total / (1024 ** 3), 2)
        info["disk_usage"] = {
            part.device: {
                "mountpoint": part.mountpoint,
                "fstype": part.fstype,
            }
            for part in psutil.disk_partitions(all=False)
        }

    info["bios_serial"] = run_command("wmic bios get serialnumber")
    info["model"] = run_command("wmic computersystem get model,manufacturer")
    return info


def export_report(data: dict, output_dir: str = "reports") -> dict:
    Path(output_dir).mkdir(exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    json_path = Path(output_dir) / f"hades_report_{timestamp}.json"
    txt_path = Path(output_dir) / f"hades_report_{timestamp}.txt"
    html_path = Path(output_dir) / f"hades_report_{timestamp}.html"

    json_path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    txt_path.write_text("\n".join(f"{k}: {v}" for k, v in data.items()), encoding="utf-8")
    html_path.write_text(
        "<html><body><h1>HadesTools Report</h1><pre>" +
        json.dumps(data, indent=2, ensure_ascii=False) +
        "</pre></body></html>",
        encoding="utf-8",
    )
    return {"json": str(json_path), "txt": str(txt_path), "html": str(html_path)}
