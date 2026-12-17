import os

from app import get_db, hash_password



def main():
    email = os.getenv("ADMIN_EMAIL", "admin@rodakita.local")
    password = os.getenv("ADMIN_PASSWORD", "Admin12345")
    connection = get_db()
    try:
        cursor = connection.cursor()
        cursor.execute("SELECT id_user FROM users WHERE email=%s", (email,))
        if cursor.fetchone():
            print(f"Akun admin {email} sudah tersedia.")
            return
        cursor.execute(
            """INSERT INTO users(nama,email,password,role)
               VALUES(%s,%s,%s,'admin')""",
            ("Administrator RodaKita", email, hash_password(password)),
        )
        connection.commit()
        print(f"Akun admin berhasil dibuat. Email: {email}")
        print("Atur ADMIN_PASSWORD sebelum membuat akun admin di lingkungan produksi.")
    finally:
        connection.close()


if __name__ == "__main__":
    main()
