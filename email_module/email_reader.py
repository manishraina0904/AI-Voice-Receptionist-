import imaplib
import email

from voice_module.speak import speak_list


def check_email():

    print("DEBUG check_email start")

    username = "davidmucin6005@gmail.com"
    password = "rhhjulrqnmdlshoz"

    lines = []

    try:

        mail = imaplib.IMAP4_SSL("imap.gmail.com")

        mail.login(username, password)

        mail.select("inbox")

        status, data = mail.search(None, "UNSEEN")

        mail_ids = data[0].split()

        count = len(mail_ids)

        print("COUNT:", count)

        if count == 0:

            lines.append("You have no new emails")

        else:

            lines.append(f"You have {count} new emails")

            # read last 3 emails only (important)
            last_mails = mail_ids[-3:]

            for num in last_mails:

                status, data = mail.fetch(num, "(RFC822)")

                raw_email = data[0][1]

                msg = email.message_from_bytes(raw_email)

                subject = msg["subject"]
                sender = msg["from"]

                lines.append("Mail from")
                lines.append(sender)

                if subject:
                    lines.append("Subject")
                    lines.append(subject)

        mail.logout()

    except Exception as e:

        print("EMAIL ERROR:", e)
        lines.append("Email check failed")

    speak_list(lines)