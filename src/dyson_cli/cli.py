"""Main CLI interface for dyson-cli."""
import sys
import json
import click
from .auth import login
from .config import Config
from .controller import DysonController
from .discovery import discover_dyson_devices


@click.group()
@click.version_option(version="0.1.0")
def cli():
    """Control Dyson Hot+Cool fan/heater/purifier from terminal."""
    pass


@cli.group()
def auth():
    """Authentication commands."""
    pass


@auth.command()
@click.option("--email", help="Dyson account email")
@click.option("--region", help="Region code (US, GB, FR, etc)")
def login_cmd(email, region):
    """Login to Dyson cloud."""
    try:
        devices = login(email, region)
        click.echo(f"✓ Logged in. Found {len(devices)} device(s):")
        for d in devices:
            click.echo(f"  - {d.name} ({d.serial})")
    except Exception as e:
        click.echo(f"✗ Login failed: {e}", err=True)
        sys.exit(1)


@cli.command()
@click.option("--json", "json_output", is_flag=True, help="JSON output")
def devices(json_output):
    """List discovered devices."""
    config = Config()
    devs = config.load_devices()

    if not devs:
        click.echo("No devices found. Run 'dyson-cli auth login' first.", err=True)
        sys.exit(1)

    if json_output:
        click.echo(json.dumps(devs, indent=2))
    else:
        for d in devs:
            click.echo(f"{d['name']} ({d['serial']}) - {d['product_type']}")


@cli.command()
@click.option("--timeout", default=10, help="Discovery timeout in seconds")
@click.option("--json", "json_output", is_flag=True, help="JSON output")
def discover(timeout, json_output):
    """Scan network for Dyson devices."""
    click.echo(f"Scanning network for Dyson devices (timeout: {timeout}s)...")

    try:
        devices_found = discover_dyson_devices(timeout=timeout)

        if not devices_found:
            click.echo("No Dyson devices found on the network.", err=True)
            click.echo("\nTroubleshooting:", err=True)
            click.echo("- Ensure device is powered on and connected to WiFi", err=True)
            click.echo("- Check you're on the same network", err=True)
            click.echo("- Try increasing --timeout", err=True)
            sys.exit(1)

        if json_output:
            click.echo(json.dumps(devices_found, indent=2))
        else:
            click.echo(f"\n✓ Found {len(devices_found)} device(s):\n")
            for dev in devices_found:
                click.echo(f"Device: {dev['name']}")
                click.echo(f"  IP Addresses: {', '.join(dev['addresses'])}")
                click.echo(f"  Port: {dev['port']}")
                if dev['properties']:
                    click.echo(f"  Properties: {dev['properties']}")
                click.echo()
    except Exception as e:
        click.echo(f"Discovery failed: {e}", err=True)
        sys.exit(1)


def get_controller(device_serial=None, ip=None):
    """Get connected controller instance."""
    config = Config()
    devs = config.load_devices()
    
    if not devs:
        click.echo("No devices found. Run 'dyson-cli auth login' first.", err=True)
        sys.exit(1)
    
    # Use first device if no serial specified
    device = devs[0] if not device_serial else next(
        (d for d in devs if d["serial"] == device_serial), None
    )
    
    if not device:
        click.echo(f"Device {device_serial} not found.", err=True)
        sys.exit(1)
    
    controller = DysonController(device)
    
    if not ip:
        click.echo("Error: --ip required (auto-discovery coming soon)", err=True)
        sys.exit(1)
    
    try:
        controller.connect(ip)
        return controller
    except Exception as e:
        click.echo(f"Connection failed: {e}", err=True)
        sys.exit(1)


@cli.command()
@click.option("--device", help="Device serial")
@click.option("--ip", required=True, help="Device IP address")
@click.option("--json", "json_output", is_flag=True, help="JSON output")
def status(device, ip, json_output):
    """Show current device state."""
    controller = get_controller(device, ip)
    
    try:
        state = controller.get_status()
        
        if json_output:
            click.echo(json.dumps(state, indent=2))
        else:
            click.echo("Device Status:")
            for key, val in state.items():
                if val is not None:
                    click.echo(f"  {key}: {val}")
    finally:
        controller.disconnect()


@cli.command()
@click.argument("state", type=click.Choice(["on", "off"]))
@click.option("--device", help="Device serial")
@click.option("--ip", required=True, help="Device IP address")
def power(state, device, ip):
    """Toggle power on/off."""
    controller = get_controller(device, ip)
    
    try:
        if state == "on":
            controller.power_on()
            click.echo("✓ Powered on")
        else:
            controller.power_off()
            click.echo("✓ Powered off")
    finally:
        controller.disconnect()


@cli.command()
@click.argument("speed", type=int)
@click.option("--device", help="Device serial")
@click.option("--ip", required=True, help="Device IP address")
def fan(speed, device, ip):
    """Set fan speed (0-10)."""
    if speed < 0 or speed > 10:
        click.echo("Speed must be 0-10", err=True)
        sys.exit(2)
    
    controller = get_controller(device, ip)
    
    try:
        controller.set_fan_speed(speed)
        click.echo(f"✓ Fan speed set to {speed}")
    finally:
        controller.disconnect()


@cli.command()
@click.argument("state", type=click.Choice(["on", "off"]))
@click.option("--device", help="Device serial")
@click.option("--ip", required=True, help="Device IP address")
def heat(state, device, ip):
    """Toggle heating on/off."""
    controller = get_controller(device, ip)
    
    try:
        controller.set_heat_mode(state == "on")
        click.echo(f"✓ Heating {state}")
    finally:
        controller.disconnect()


@cli.command()
@click.argument("celsius", type=int)
@click.option("--device", help="Device serial")
@click.option("--ip", required=True, help="Device IP address")
def temp(celsius, device, ip):
    """Set target temperature (Celsius)."""
    if celsius < 1 or celsius > 37:
        click.echo("Temperature must be 1-37°C", err=True)
        sys.exit(2)
    
    controller = get_controller(device, ip)
    
    try:
        controller.set_heat_target(celsius)
        click.echo(f"✓ Target temperature set to {celsius}°C")
    finally:
        controller.disconnect()


@cli.command()
@click.argument("state", type=click.Choice(["on", "off"]))
@click.option("--device", help="Device serial")
@click.option("--ip", required=True, help="Device IP address")
def oscillate(state, device, ip):
    """Toggle oscillation on/off."""
    controller = get_controller(device, ip)
    
    try:
        controller.set_oscillation(state == "on")
        click.echo(f"✓ Oscillation {state}")
    finally:
        controller.disconnect()


@cli.command()
@click.argument("state", type=click.Choice(["on", "off"]))
@click.option("--device", help="Device serial")
@click.option("--ip", required=True, help="Device IP address")
def night_mode(state, device, ip):
    """Toggle night mode on/off."""
    controller = get_controller(device, ip)
    
    try:
        controller.set_night_mode(state == "on")
        click.echo(f"✓ Night mode {state}")
    finally:
        controller.disconnect()


if __name__ == "__main__":
    cli()
