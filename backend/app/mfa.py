import io
import base64
import pyotp
import qrcode


def generate_secret() -> str:
    return pyotp.random_base32()


def generate_qr_data_url(secret: str, username: str) -> str:
    uri = pyotp.totp.TOTP(secret).provisioning_uri(
        name=username,
        issuer_name="Group12 Webshop",
    )
    img = qrcode.make(uri)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    encoded = base64.b64encode(buf.getvalue()).decode("ascii")
    return f"data:image/png;base64,{encoded}"


def verify_code(secret: str, code: str) -> bool:
    return pyotp.TOTP(secret).verify(code, valid_window=1)
