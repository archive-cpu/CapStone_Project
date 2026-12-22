import os
import time
import pymysql

INPUT_FILE = "real_auth.log"
LOG_FILE = "loader.log"


def log(message):
    with open(LOG_FILE, "a") as file:
        file.write(time.strftime("%Y-%m-%d %H:%M:%S") + " " + message + "\n")


def parse_line(line):
    words = line.split()

    if "Failed password" not in line:
        return None

    if "for" not in words or "from" not in words:
        return None

    timestamp = words[0]
    logged_at = timestamp[:10] + " " + timestamp[11:19]

    position = words.index("for")

    if words[position + 1] == "invalid":
        username = words[position + 3]
        invalid = 1
    else:
        username = words[position + 1]
        invalid = 0

    ip = words[words.index("from") + 1]

    return (logged_at, username, ip, invalid)


def main():
    log("Loader started")

    if not os.path.exists(INPUT_FILE):
        print("Log file not found")
        log("Log file not found")
        return

    password = input("MariaDB password: ")

    try:
        db = pymysql.connect(
            host="localhost",
            user="tester",
            password=password,
            database="loganalyzer_test"
        )

        cursor = db.cursor()

        with open(INPUT_FILE) as file:
            for line in file:
                record = parse_line(line)

                if record is not None:
                    cursor.execute(
                        "SELECT id FROM failed_logins WHERE logged_at=%s AND username=%s AND ip=%s",
                        record[:3]
                    )

                    if cursor.fetchone() is None:
                        cursor.execute(
                            "INSERT INTO failed_logins (logged_at, username, ip, is_invalid_user) VALUES (%s, %s, %s, %s)",
                            record
                        )

        db.commit()
        db.close()

        print("Import completed")
        log("Import completed")

    except pymysql.MySQLError:
        print("Database connection failed")
        log("Database connection failed")


main()
