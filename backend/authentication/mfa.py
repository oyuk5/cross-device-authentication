import os
import pyotp
from cryptography.fernet import Fernet


class MFA:
    def __init__(self):
        self.key = os.getenv("MFA_KEY", "key")

        # TODO: is this cipher good enough?
        self.cipher = Fernet(self.key)

    def generate_key(self) -> tuple[str, str]:
        """Generate new random secret key

        Returns:
            tuple[str, str]: the generated secret, the ecrypted secret
        """
        secret = pyotp.random_base32()
        encrypted_secret = self.cipher.encrypt(secret.encode()).decode()
        return secret, encrypted_secret

    def get_url(self, plain_secret: str, username: str) -> str:
        """Get url for MFA setup

        Args:
            plain_secret (str): the secret key of the user
            username (str): the username of the user

        Returns:
            str: the url to show in QR code for MFA setup
        """
        url = pyotp.totp.TOTP(plain_secret).provisioning_uri(
            name=username,
            issuer_name="Adaptive MFA"
        )
        return url

    def verify(self, encrypted_secret: str, code: str) -> bool:
        """Verify MFA code for the user

        Args:
            encrypted_secret (str): the encrypted secret key of the user
            code (str): the code to verify

        Returns:
            bool: True if verification is success, False otherwise
        """
        secret = self.cipher.decrypt(encrypted_secret.encode()).decode()

        totp = pyotp.totp.TOTP(secret)
        valid = totp.verify(code, valid_window=1)
        return valid
