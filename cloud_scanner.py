import os

def scan_target(target):
    print(f"--- Starting Cloud Recon for: {target} ---")
    
    # פקודת Nmap מתקדמת:
    # -sV: מזהה גרסאות של שירותים
    # -T4: קצב סריקה מהיר
    command = f"nmap -sV -T4 {target}"
    
    print(f"[*] Running command: {command}\n")
    output = os.popen(command).read()
    
    print(output)
    
    # ניתוח תוצאות פשוט (AppSec / Cloud Security logic)
    if "80/tcp open" in output or "443/tcp open" in output:
        print("[!] Alert: Web services detected. Ensure SSL/TLS is configured.")
    if "22/tcp open" in output:
        print("[!] Alert: SSH port is open. Ensure it's not accessible from the whole internet!")
    if "3306/tcp open" in output:
        print("[CRITICAL] Danger: Database port (MySQL) is exposed to the cloud!")

if __name__ == "__main__":
    # נשתמש בשרת הניסויים ככתובת מטרה
    target_addr = "scanme.nmap.org"
    scan_target(target_addr)