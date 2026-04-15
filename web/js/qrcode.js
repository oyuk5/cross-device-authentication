const container = document.getElementById("qr-code");
container.innerHTML = "";

new QRCode(container, "otpauth://totp/Adaptive%20MFA:student1?secret=54DDHSFQSL3XN7ZOIWXE43FTM2XRV54D&issuer=Adaptive%20MFA");