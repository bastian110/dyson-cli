"""Configuration management for dyson-cli."""
import json
from pathlib import Path
from typing import Optional


class Config:
    """Manage credentials and device cache."""

    def __init__(self):
        self.config_dir = Path.home() / ".config" / "dyson-cli"
        self.config_dir.mkdir(parents=True, exist_ok=True)
        self.creds_file = self.config_dir / "credentials.json"
        self.devices_file = self.config_dir / "devices.json"

    def save_credentials(self, email: str, region: str):
        """Save cloud credentials."""
        data = {"email": email, "region": region}
        self.creds_file.write_text(json.dumps(data, indent=2))

    def load_credentials(self) -> Optional[dict]:
        """Load saved credentials."""
        if not self.creds_file.exists():
            return None
        return json.loads(self.creds_file.read_text())

    def save_devices(self, devices: list):
        """Cache discovered devices."""
        data = [
            {
                "serial": d.serial,
                "name": d.name,
                "product_type": d.product_type,
                "credential": d.credential,
            }
            for d in devices
        ]
        self.devices_file.write_text(json.dumps(data, indent=2))

    def load_devices(self) -> Optional[list]:
        """Load cached devices."""
        if not self.devices_file.exists():
            return None
        return json.loads(self.devices_file.read_text())

    def clear(self):
        """Clear all stored config."""
        self.creds_file.unlink(missing_ok=True)
        self.devices_file.unlink(missing_ok=True)
