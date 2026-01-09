"""Device control logic."""
from libdyson import get_device
from libdyson.const import MessageType


class DysonController:
    """Control a Dyson device."""

    def __init__(self, device_config: dict):
        """Initialize with device config from cache."""
        self.device = get_device(
            serial=device_config["serial"],
            credential=device_config["credential"],
            device_type=device_config["product_type"]
        )
        self.connected = False

    def connect(self, ip: str = None):
        """Connect to device. Auto-discover if no IP provided."""
        if ip:
            self.device.connect(ip)
        else:
            # TODO: Auto-discovery via zeroconf
            raise ValueError("IP address required for now. Use --ip flag.")
        self.connected = True

    def disconnect(self):
        """Disconnect from device."""
        if self.connected:
            self.device.disconnect()
            self.connected = False

    def get_status(self) -> dict:
        """Get current device state."""
        return {
            "power": self.device.is_on,
            "fan_speed": self.device.speed if hasattr(self.device, 'speed') else None,
            "heat_mode": self.device.heat_mode_is_on if hasattr(self.device, 'heat_mode_is_on') else None,
            "heat_target": self.device.heat_target if hasattr(self.device, 'heat_target') else None,
            "oscillation": self.device.oscillation if hasattr(self.device, 'oscillation') else None,
            "night_mode": self.device.night_mode if hasattr(self.device, 'night_mode') else None,
            "temperature": self.device.temperature if hasattr(self.device, 'temperature') else None,
            "humidity": self.device.humidity if hasattr(self.device, 'humidity') else None,
        }

    def power_on(self):
        """Turn device on."""
        self.device.turn_on()

    def power_off(self):
        """Turn device off."""
        self.device.turn_off()

    def set_fan_speed(self, speed: int):
        """Set fan speed (0-10 or 'auto')."""
        if speed == 0:
            self.device.disable_continuous_monitoring()
        else:
            self.device.set_speed(speed)

    def set_heat_mode(self, enabled: bool):
        """Toggle heat mode."""
        if hasattr(self.device, 'enable_heat_mode'):
            if enabled:
                self.device.enable_heat_mode()
            else:
                self.device.disable_heat_mode()

    def set_heat_target(self, celsius: int):
        """Set target temperature in Celsius."""
        if hasattr(self.device, 'set_heat_target'):
            # Convert to Kelvin (Dyson uses Kelvin * 10)
            kelvin = (celsius + 273.15) * 10
            self.device.set_heat_target(int(kelvin))

    def set_oscillation(self, enabled: bool):
        """Toggle oscillation."""
        if hasattr(self.device, 'enable_oscillation'):
            if enabled:
                self.device.enable_oscillation()
            else:
                self.device.disable_oscillation()

    def set_night_mode(self, enabled: bool):
        """Toggle night mode."""
        if hasattr(self.device, 'enable_night_mode'):
            if enabled:
                self.device.enable_night_mode()
            else:
                self.device.disable_night_mode()
