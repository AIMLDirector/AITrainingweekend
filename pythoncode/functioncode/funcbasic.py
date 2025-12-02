def func1():
    pass
    print("successfully called func1")

# func1()

def f2(a:int = 6,b:int=8): 
    c = a + b 
    print(a)
    print(b)
    print(c)
    
# f2(5,6)

def f3(name:str="kumar", age:int=40):
    print("name:", name)
    print("age:", age)

# f3("Alice", 30)
# f3()


def detect_failed_log(logs):
    failed_logs = []
    no_failed_log = []
    for log in logs:
        if "failed" in log.lower():
            failed_logs.append(log)
        else:
            no_failed_log.append(log)

    return failed_logs, no_failed_log


log_list = [
        "User login successful",
        "File upload failed",
        "Database connection established",
        "Payment processing failed",
        "User logout successful"
    ]

print(detect_failed_log(log_list))


def check_password_strength(password: str) -> str:
    import re
    if len(password) >= 8 and re.search("[a-z]", password) and re.search("[A-Z]", password) and re.search("[0-9]", password) and re.search("[@#$%^&+=]", password):
        return "Strong"
    else:
        return "Weak"

print(check_password_strength("Password123$"))
print(check_password_strength("weakpass"))


list_domain = ["example.com", "test.org", "sample.net"] 

def validate_email(email: str, domains: list):
    domain_part = email.split("@")[-1]   
    return domain_part in domains

   
print(validate_email("arun@example.co.uk", list_domain))


list_domain = ["example.com", "test.org", "sample.net"] 
email_id = ["admin@xyz.com", "test@example.com", "spam@phishing.org"]     
    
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


valid_email_id, invalid_email_id = classify_emails(email_id, list_domain)
print("Valid Emails:", valid_email_id)
print("Invalid Emails:", invalid_email_id)
