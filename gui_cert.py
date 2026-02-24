import tkinter as tk
from tkinter import messagebox
from cryptography import x509
from cryptography.x509.oid import NameOID
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from datetime import datetime, timedelta


def create_cert():
    try:
        private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=2048
        )

        name = x509.Name([
            x509.NameAttribute(NameOID.COUNTRY_NAME, country.get()),
            x509.NameAttribute(NameOID.STATE_OR_PROVINCE_NAME, state.get()),
            x509.NameAttribute(NameOID.LOCALITY_NAME, city.get()),
            x509.NameAttribute(NameOID.ORGANIZATION_NAME, org.get()),
            x509.NameAttribute(NameOID.COMMON_NAME, cn.get()),
        ])

        cert = (
            x509.CertificateBuilder()
            .subject_name(name)
            .issuer_name(name)
            .public_key(private_key.public_key())
            .serial_number(x509.random_serial_number())
            .not_valid_before(datetime.utcnow())
            .not_valid_after(datetime.utcnow() + timedelta(days=365))
            .sign(private_key, hashes.SHA256())
        )

        # .crt saqlash
        with open("certificate.crt", "wb") as f:
            f.write(cert.public_bytes(serialization.Encoding.PEM))

        # .key saqlash
        with open("private.key", "wb") as f:
            f.write(
                private_key.private_bytes(
                    encoding=serialization.Encoding.PEM,
                    format=serialization.PrivateFormat.TraditionalOpenSSL,
                    encryption_algorithm=serialization.NoEncryption()
                )
            )

        messagebox.showinfo("OK", "Sertifikat va kalit yaratildi!")

    except Exception as e:
        messagebox.showerror("Xato", str(e))


root = tk.Tk()
root.title("Sertifikat GUI")
root.geometry("400x320")


tk.Label(root, text="Davlat kodi (UZ):").pack()
country = tk.Entry(root)
country.insert(0, "UZ")
country.pack()


tk.Label(root, text="Viloyat (Jizzakh):").pack()
state = tk.Entry(root)
state.insert(0, "Jizzakh")
state.pack()


tk.Label(root, text="Tuman (Gallaorol):").pack()
city = tk.Entry(root)
city.insert(0, "Gallaorol")
city.pack()


tk.Label(root, text="Tashkilot (Cyber Games):").pack()
org = tk.Entry(root)
org.insert(0, "Cyber Games")
org.pack()


tk.Label(root, text="Ism (Suhrob Abdulayev):").pack()
cn = tk.Entry(root)
cn.insert(0, "Suhrob Abdulayev")
cn.pack()


tk.Button(root, text="Sertifikat yaratish", command=create_cert).pack(pady=15)

root.mainloop()
