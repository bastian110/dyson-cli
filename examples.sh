#!/bin/bash
# Example usage of dyson-cli
# Replace 192.168.1.100 with your actual device IP

# First time setup
# uv run dyson-cli auth login

# List devices
uv run dyson-cli devices

# Check device status
uv run dyson-cli status --ip 192.168.1.100

# Morning routine: turn on with heating
uv run dyson-cli power on --ip 192.168.1.100
uv run dyson-cli heat on --ip 192.168.1.100
uv run dyson-cli temp 21 --ip 192.168.1.100
uv run dyson-cli fan 3 --ip 192.168.1.100
uv run dyson-cli oscillate on --ip 192.168.1.100

# Quick temp check
uv run dyson-cli status --ip 192.168.1.100 --json | grep temperature

# Night mode
uv run dyson-cli night-mode on --ip 192.168.1.100
uv run dyson-cli fan 2 --ip 192.168.1.100

# Power off
uv run dyson-cli power off --ip 192.168.1.100
