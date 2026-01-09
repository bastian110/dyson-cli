# dyson-cli

Control your Dyson Hot+Cool fan/heater/purifier from the terminal.

## Features

- Cloud authentication with Dyson account
- Full device control: power, fan speed, heating, temperature, oscillation, night mode
- JSON output for scripting
- Live status monitoring

## Installation

```bash
cd ~/Projects/dyson-cli
uv sync
```

## Quick Start

### 1. Login to Dyson Cloud

```bash
dyson-cli auth login
```

You'll be prompted for:
- Email address
- Region code (e.g., US, GB, FR)
- Password
- OTP verification code (sent to email)

### 2. List Devices

```bash
dyson-cli devices
```

### 3. Get Device IP

Find your Dyson device IP from your router or network scanner. Auto-discovery coming soon.

### 4. Control Your Device

```bash
# Power on/off
dyson-cli power on --ip 192.168.1.100

# Set fan speed (0-10)
dyson-cli fan 5 --ip 192.168.1.100

# Enable heating
dyson-cli heat on --ip 192.168.1.100

# Set target temperature
dyson-cli temp 22 --ip 192.168.1.100

# Toggle oscillation
dyson-cli oscillate on --ip 192.168.1.100

# Night mode
dyson-cli night-mode on --ip 192.168.1.100

# Check status
dyson-cli status --ip 192.168.1.100

# JSON output
dyson-cli status --ip 192.168.1.100 --json
```

## Commands

| Command | Description |
|---------|-------------|
| `auth login` | Login to Dyson cloud |
| `devices` | List discovered devices |
| `discover` | Scan network for Dyson devices |
| `status` | Show current device state |
| `air-quality` | Show air quality metrics (PM2.5, PM10, VOC, NO2, filters) |
| `power {on\|off}` | Toggle power |
| `fan 0-10` | Set fan speed |
| `heat {on\|off}` | Toggle heating |
| `temp <celsius>` | Set target temperature (1-37°C) |
| `oscillate {on\|off}` | Toggle oscillation |
| `night-mode {on\|off}` | Toggle night mode |

## Options

- `--device <serial>` - Target specific device (default: first)
- `--ip <address>` - Device IP address (required for now)
- `--json` - JSON output
- `--help` - Show help

## Configuration

Credentials and device cache stored in:
- `~/.config/dyson-cli/credentials.json`
- `~/.config/dyson-cli/devices.json`

## Supported Models

- Pure Hot+Cool (HP01, HP04, HP07)
- Other models via libdyson-neon (untested)

## Examples

```bash
# Morning routine
dyson-cli power on --ip 192.168.1.100
dyson-cli heat on --ip 192.168.1.100
dyson-cli temp 21 --ip 192.168.1.100
dyson-cli fan 3 --ip 192.168.1.100

# Check air quality
dyson-cli air-quality --ip 192.168.1.100

# Air quality with JSON
dyson-cli air-quality --ip 192.168.1.100 --json | jq '.pm2_5'

# Night routine
dyson-cli night-mode on --ip 192.168.1.100
dyson-cli fan 2 --ip 192.168.1.100

# Quick status check
dyson-cli status --ip 192.168.1.100 --json | jq '.temperature'
```

## Troubleshooting

**Connection Issues:**
- Verify device IP with `ping <ip>`
- Ensure device is on same network
- Check firewall settings (MQTT port 1883)

**Login Issues:**
- Double-check region code
- Ensure 2FA/OTP is enabled in Dyson app
- Check email spam folder for OTP

## Development

Built with:
- [libdyson-neon](https://github.com/libdyson-wg/libdyson-neon) - Python library for Dyson devices
- [Click](https://click.palletsprojects.com/) - CLI framework

## Roadmap

- [x] Auto-discovery via zeroconf
- [x] Air quality monitoring (PM2.5, PM10, VOC, NO2)
- [x] Filter status/alerts
- [ ] Live `watch` command with continuous updates
- [ ] Batch operations
- [ ] Shell completion
- [ ] Historical air quality logging

## Sources

Research based on:
- [libdyson-neon](https://github.com/libdyson-wg/libdyson-neon)
- [libdyson](https://github.com/shenxn/libdyson)
- [libpurecoollink](https://github.com/CharlesBlonde/libpurecoollink)
- [Home Assistant Dyson Integration](https://github.com/shenxn/ha-dyson)
