
from subfunc import classify_emails,check_password_strength

list_domain = ["example.com", "test.org", "sample.net"] 
email_id = ["admin@xyz.com", "test@example.com", "spam@phishing.org"] 

valid_email_id, invalid_email_id = classify_emails(email_id, list_domain)
print("Valid Emails:", valid_email_id)
print("Invalid Emails:", invalid_email_id)

print(check_password_strength("Password123$"))


# in-build function given by python 
# print()
# input()

# custom function created by the users

# classify_emails()
# check_password_strength()
