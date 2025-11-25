# ---------------------------------------------------------
#     SIMPLE X.509 TOOL – LAB EXAM VERSION
# ---------------------------------------------------------

from cryptography import x509
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.x509.oid import NameOID
from cryptography.hazmat.backends import default_backend
import datetime


# ---------------------------------------------------------
# 1. PARSE CERTIFICATE
# ---------------------------------------------------------
def parse_certificate():
    path = input("Enter certificate file (PEM): ").strip()
    with open(path, "rb") as f:
        data = f.read()
    cert = x509.load_pem_x509_certificate(data)

    print("\n--- Certificate Info ---")
    print("Version:", cert.version.name)
    print("Serial Number:", cert.serial_number)
    print("Issuer:", cert.issuer.rfc4514_string())
    print("Subject:", cert.subject.rfc4514_string())
    print("Valid From:", cert.not_valid_before)
    print("Valid To  :", cert.not_valid_after)
    print("Signature Algorithm:", cert.signature_hash_algorithm.name)
    print("Fingerprint (SHA256):", cert.fingerprint(hashes.SHA256()).hex())
    print("-------------------------\n")


# ---------------------------------------------------------
# 2. VERIFY SIMPLE CERTIFICATE CHAIN
# ---------------------------------------------------------
def verify_chain():
    ee_path = input("End-Entity cert (PEM): ")
    ca_path = input("CA cert (PEM): ")

    end_cert = x509.load_pem_x509_certificate(open(ee_path, "rb").read())
    ca_cert  = x509.load_pem_x509_certificate(open(ca_path, "rb").read())

    print("\n--- Checking Chain ---")

    # 1. Issuer–Subject match
    if end_cert.issuer != ca_cert.subject:
        print("❌ Issuer/Subject mismatch → Not a valid chain")
        return
    print("✔ Issuer matches CA subject")

    # 2. Validity period
    now = datetime.datetime.utcnow()
    if not (end_cert.not_valid_before <= now <= end_cert.not_valid_after):
        print("❌ End certificate expired")
        return
    if not (ca_cert.not_valid_before <= now <= ca_cert.not_valid_after):
        print("❌ CA certificate expired")
        return
    print("✔ Certificates are within validity period")

    # 3. Signature verification
    try:
        ca_cert.public_key().verify(
            end_cert.signature,
            end_cert.tbs_certificate_bytes,
            padding.PKCS1v15(),
            end_cert.signature_hash_algorithm
        )
        print("✔ Signature verified")
    except Exception:
        print("❌ Signature invalid")
        return

    print("✔ Chain is valid!\n")


# ---------------------------------------------------------
# 3. SIMPLE CA: CREATE ROOT CA + ISSUE CERTIFICATES
# ---------------------------------------------------------
def simple_ca():
    print("\n--- Simple CA ---")
    print("1) Create Root CA")
    print("2) Issue Certificate")
    print("3) Back")
    c = input("Choice: ")

    # 1) Create Root CA
    if c == "1":
        key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        subject = issuer = x509.Name([
            x509.NameAttribute(NameOID.COUNTRY_NAME, "IN"),
            x509.NameAttribute(NameOID.ORGANIZATION_NAME, "My Root CA"),
            x509.NameAttribute(NameOID.COMMON_NAME, "My Root CA"),
        ])

        cert = (
            x509.CertificateBuilder()
            .subject_name(subject)
            .issuer_name(issuer)
            .public_key(key.public_key())
            .serial_number(x509.random_serial_number())
            .not_valid_before(datetime.datetime.utcnow())
            .not_valid_after(datetime.datetime.utcnow() + datetime.timedelta(days=3650))
            .add_extension(x509.BasicConstraints(ca=True, path_length=None), critical=True)
            .sign(key, hashes.SHA256())
        )

        open("root_ca.pem", "wb").write(cert.public_bytes(serialization.Encoding.PEM))
        open("root_ca_key.pem", "wb").write(
            key.private_bytes(
                serialization.Encoding.PEM,
                serialization.PrivateFormat.TraditionalOpenSSL,
                serialization.NoEncryption()
            )
        )

        print("✔ Root CA created (root_ca.pem + root_ca_key.pem)\n")

    # 2) Issue certificate from CA
    elif c == "2":
        ca_cert = x509.load_pem_x509_certificate(open("root_ca.pem", "rb").read())
        ca_key  = serialization.load_pem_private_key(open("root_ca_key.pem", "rb").read(), None)

        common_name = input("Enter Common Name (CN): ")
        subject = x509.Name([
            x509.NameAttribute(NameOID.COUNTRY_NAME, "IN"),
            x509.NameAttribute(NameOID.ORGANIZATION_NAME, "Demo Org"),
            x509.NameAttribute(NameOID.COMMON_NAME, common_name),
        ])

        key = rsa.generate_private_key(public_exponent=65537, key_size=2048)

        cert = (
            x509.CertificateBuilder()
            .subject_name(subject)
            .issuer_name(ca_cert.subject)
            .public_key(key.public_key())
            .serial_number(x509.random_serial_number())
            .not_valid_before(datetime.datetime.utcnow())
            .not_valid_after(datetime.datetime.utcnow() + datetime.timedelta(days=365))
            .add_extension(x509.BasicConstraints(ca=False, path_length=None), critical=True)
            .sign(ca_key, hashes.SHA256())
        )

        open(f"{common_name}.pem", "wb").write(cert.public_bytes(serialization.Encoding.PEM))
        open(f"{common_name}_key.pem", "wb").write(
            key.private_bytes(
                serialization.Encoding.PEM,
                serialization.PrivateFormat.TraditionalOpenSSL,
                serialization.NoEncryption()
            )
        )

        print(f"✔ Certificate issued: {common_name}.pem\n")


# ---------------------------------------------------------
# MENU
# ---------------------------------------------------------
def menu():
    print("\nX.509 LAB TOOL")
    print("1) Parse Certificate")
    print("2) Verify Chain")
    print("3) Simple CA")
    print("4) Exit")
    return input("Choice: ")


def main():
    while True:
        ch = menu()
        if ch == "1":
            parse_certificate()
        elif ch == "2":
            verify_chain()
        elif ch == "3":
            simple_ca()
        elif ch == "4":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
