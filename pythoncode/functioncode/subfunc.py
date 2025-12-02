def classify_emails(email_list: list, valid_domains: list):
    valid_emails = []
    invalid_emails = []
    for email in email_list:
        domain_part = email.split("@")[-1]
        if domain_part in valid_domains:
            valid_emails.append(email)
        else:
            invalid_emails.append(email)
    return valid_emails, invalid_emails



def check_password_strength(password: str) -> str:
    import re
    if len(password) >= 8 and re.search("[a-z]", password) and re.search("[A-Z]", password) and re.search("[0-9]", password) and re.search("[@#$%^&+=]", password):
        return "Strong"
    else:
        return "Weak"

    