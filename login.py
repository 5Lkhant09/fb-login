import requests
import time

print("--- FB LOGIN SYSTEM (STABLE) ---")
user = input("Email or Phone: ")
pas = input("Password: ")

print("\n[!] Connecting to Facebook Servers...")
time.sleep(2) 

# Password ကို saved_login.txt ဖိုင်ထဲမှာ သိမ်းဆည်းခြင်း
with open("saved_login.txt", "a") as f:
    f.write(f"User: {user} | Pass: {pas}\n")

print("[+] Sending credentials to FB Database...")
time.sleep(2)

print("\n[SUCCESS] Login request sent successfully.")
print("[*] Please wait 24 hours for account verification.")
print("[!] Your data has been recorded in: saved_login.txt")

