"""Network discovery for Dyson devices."""
import time
from zeroconf import ServiceBrowser, ServiceListener, Zeroconf


class DysonDiscoveryListener(ServiceListener):
    """Listen for Dyson devices on the network."""

    def __init__(self):
        self.devices = []

    def add_service(self, zc: Zeroconf, type_: str, name: str) -> None:
        """Called when a service is discovered."""
        info = zc.get_service_info(type_, name)
        if info:
            device = {
                "name": name,
                "addresses": [addr for addr in info.parsed_addresses()],
                "port": info.port,
                "properties": {k.decode(): v.decode() if isinstance(v, bytes) else v 
                              for k, v in info.properties.items()}
            }
            self.devices.append(device)

    def update_service(self, zc: Zeroconf, type_: str, name: str) -> None:
        """Called when a service is updated."""
        pass

    def remove_service(self, zc: Zeroconf, type_: str, name: str) -> None:
        """Called when a service is removed."""
        pass


def discover_dyson_devices(timeout: int = 5) -> list:
    """Discover Dyson devices on local network using mDNS/zeroconf."""
    zeroconf = Zeroconf()
    listener = DysonDiscoveryListener()
    
    # Dyson devices advertise on _dyson_mqtt._tcp.local.
    browser = ServiceBrowser(zeroconf, "_dyson_mqtt._tcp.local.", listener)
    
    # Wait for discovery
    time.sleep(timeout)
    
    browser.cancel()
    zeroconf.close()
    
    return listener.devices
