"""Authentication with Dyson Cloud API."""
from getpass import getpass
from libdyson.cloud import DysonAccount
from .config import Config


def login(email: str = None, region: str = None):
    """Login to Dyson cloud and fetch devices."""
    if not email:
        email = input("Email: ")
    if not region:
        region = input("Region code (e.g., US, GB, FR): ")

    account = DysonAccount()
    
    try:
        verify = account.login_email_otp(email, region)
        password = getpass("Password: ")
        otp = input("Verification code (check email): ")
        verify(otp, password)
    except Exception as e:
        raise RuntimeError(f"Login failed: {e}")

    # Fetch devices
    devices = account.devices()
    
    # Save credentials and devices
    config = Config()
    config.save_credentials(email, region)
    config.save_devices(devices)
    
    return devices
