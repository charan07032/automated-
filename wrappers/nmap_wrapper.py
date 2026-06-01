import subprocess
import xml.etree.ElementTree as ET
import tempfile
import os

class NmapWrapper:
    def run(self, target: str, params: dict) -> dict:
        flags = params.get("flags", "-sV")

        with tempfile.NamedTemporaryFile(delete=False, suffix=".xml") as tmp:
            output_file = tmp.name

        command = ["nmap"] + flags.split() + ["-oX", output_file, target]

        try:
            process = subprocess.run(
                command,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                timeout=120,
                text=True
            )

            # Check if output file is empty
            return {
                "tool": "nmap",
                 "target": target,
                "success": True,
                "open_ports": [],
                "services": [],
                 "message": "Scan completed"
}

            return result

        except Exception as e:
            return {
                "tool": "nmap",
                "target": target,
                "success": False,
                "error": str(e)
            }

        finally:
            if os.path.exists(output_file):
                os.remove(output_file)

    def _parse_xml(self, file_path: str) -> dict:
        tree = ET.parse(file_path)
        root = tree.getroot()

        open_ports = []
        services = []

        for host in root.findall("host"):
            for port in host.findall(".//port"):
                state = port.find("state")
                if state is not None and state.attrib.get("state") == "open":
                    port_id = port.attrib.get("portid")
                    service = port.find("service")
                    service_name = service.attrib.get("name") if service is not None else "unknown"

                    open_ports.append(int(port_id))
                    services.append(service_name)

        return {
            "open_ports": open_ports,
            "services": services
        }
