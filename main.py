import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import socket
import hashlib
import re
import os
import requests
import psutil

# -------------------------------
# FUNCTIONS
# -------------------------------

def port_scan():
    target = entry.get()
    output.delete(1.0, tk.END)

    if not target:
        messagebox.showerror("Error", "Enter IP Address")
        return

    output.insert(tk.END, f"Scanning {target}...\n")

    for port in range(20, 1025):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.3)
        result = s.connect_ex((target, port))
        if result == 0:
            output.insert(tk.END, f"[OPEN] Port {port}\n")
        s.close()


def check_password():
    password = entry.get()
    strength = 0

    if len(password) >= 8:
        strength += 1
    if re.search("[A-Z]", password):
        strength += 1
    if re.search("[a-z]", password):
        strength += 1
    if re.search("[0-9]", password):
        strength += 1
    if re.search("[@#$%^&*]", password):
        strength += 1

    if strength <= 2:
        result = "Weak"
    elif strength == 3:
        result = "Moderate"
    else:
        result = "Strong"

    output.delete(1.0, tk.END)
    output.insert(tk.END, f"Password Strength: {result}")


def file_hash():
    file_path = filedialog.askopenfilename()

    if not file_path:
        return

    md5 = hashlib.md5()
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            md5.update(chunk)
            sha256.update(chunk)

    output.delete(1.0, tk.END)
    output.insert(tk.END, f"MD5: {md5.hexdigest()}\n")
    output.insert(tk.END, f"SHA256: {sha256.hexdigest()}")


def network_info():
    output.delete(1.0, tk.END)

    for interface, addrs in psutil.net_if_addrs().items():
        output.insert(tk.END, f"\nInterface: {interface}\n")
        for addr in addrs:
            output.insert(tk.END, f"  Address: {addr.address}\n")


def ip_lookup():
    ip = entry.get()
    output.delete(1.0, tk.END)

    try:
        response = requests.get(f"http://ip-api.com/json/{ip}")
        data = response.json()

        output.insert(tk.END, f"Country: {data['country']}\n")
        output.insert(tk.END, f"City: {data['city']}\n")
        output.insert(tk.END, f"ISP: {data['isp']}\n")

    except:
        output.insert(tk.END, "Error fetching data!")


def log_analyzer():
    file_path = filedialog.askopenfilename()

    if not file_path:
        return

    failed = 0

    with open(file_path, "r") as f:
        for line in f:
            if "failed" in line.lower():
                failed += 1

    output.delete(1.0, tk.END)
    output.insert(tk.END, f"Failed Attempts: {failed}")


# -------------------------------
# GUI SETUP
# -------------------------------

root = tk.Tk()
root.title("Cyber Security Toolkit")
root.geometry("600x500")
root.configure(bg="black")

# Title
title = tk.Label(root, text="Cyber Security Toolkit", fg="lime", bg="black", font=("Arial", 18, "bold"))
title.pack(pady=10)

# Input field
entry = tk.Entry(root, width=40, font=("Arial", 12))
entry.pack(pady=10)

# Buttons
frame = tk.Frame(root, bg="black")
frame.pack()

btn1 = tk.Button(frame, text="Port Scan", width=15, command=port_scan)
btn2 = tk.Button(frame, text="Password Check", width=15, command=check_password)
btn3 = tk.Button(frame, text="File Hash", width=15, command=file_hash)
btn4 = tk.Button(frame, text="Network Info", width=15, command=network_info)
btn5 = tk.Button(frame, text="IP Lookup", width=15, command=ip_lookup)
btn6 = tk.Button(frame, text="Log Analyzer", width=15, command=log_analyzer)

btn1.grid(row=0, column=0, padx=5, pady=5)
btn2.grid(row=0, column=1, padx=5, pady=5)
btn3.grid(row=1, column=0, padx=5, pady=5)
btn4.grid(row=1, column=1, padx=5, pady=5)
btn5.grid(row=2, column=0, padx=5, pady=5)
btn6.grid(row=2, column=1, padx=5, pady=5)

# Output box
output = scrolledtext.ScrolledText(root, width=70, height=15, bg="black", fg="white")
output.pack(pady=10)

# Run GUI
root.mainloop()