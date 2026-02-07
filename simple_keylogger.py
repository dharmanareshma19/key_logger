"""
================================================================================
ADVANCED EDUCATIONAL KEYLOGGER 
================================================================================

PROJECT OBJECTIVE:
This comprehensive application is designed to demonstrate how keystroke logging 
works in a controlled and ethical environment for educational and cybersecurity 
awareness purposes ONLY.

KEY FEATURES:
1. Keystroke Logging Demo - Captures keystrokes within permitted test area
2. How It Works - Explains keystroke capture mechanisms
3. Security Threats - Details risks of keylogger attacks
4. Prevention Methods - Comprehensive defense strategies
5. Statistics & Analysis - Real-time statistics and cybersecurity data

ETHICAL NOTICE:
- This tool captures keystrokes ONLY within the designated test input area
- NO background, system-wide, or unauthorized logging is performed
- Designed strictly for educational and cybersecurity awareness purposes
- Users must consent to all logging activities
- No data transmission to external servers

DISCLAIMER:
Unauthorized keystroke logging is ILLEGAL and violates privacy laws in most 
jurisdictions. This project is for learning purposes only. Misuse of this tool
can result in criminal charges and civil liability.

================================================================================
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
from datetime import datetime, timedelta
import os
import json
import csv
from pathlib import Path

# =======================================
# Advanced Educational Keylogger Application
# =======================================
class KeyloggerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🔐 Advanced Keylogger ")
        self.root.geometry("1000x800")
        self.root.configure(bg="#1e3c72")
        
        # State variables
        self.logging_active = True
        self.start_time = datetime.now()
        self.key_count = 0
        
        # UI Components
        self.status_label = None
        self.log_list = None
        self.search_var = None
        self.stats_label = None
        self.text_box = None
        self.stat_frames = {}
        
        self.setup_ui()
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def log_key(self, event):
        """Log a keystroke with timestamp"""
        if not self.logging_active:
            return
        
        time = datetime.now().strftime("%H:%M:%S")
        key = event.keysym
        
        # Skip logging for modifiers only
        if key in ["Shift_L", "Shift_R", "Control_L", "Control_R", "Alt_L", "Alt_R"]:
            return
        
        entry = f"{time} → {key}"
        self.log_list.insert(tk.END, entry)
        self.key_count += 1
        self.update_stats()
    
    def start_logging(self):
        """Start logging keystrokes"""
        self.logging_active = True
        self.start_time = datetime.now()
        self.key_count = 0
        self.status_label.config(text="Status: Logging ON", fg="green")
        self.update_stats()
    
    def stop_logging(self):
        """Stop logging keystrokes"""
        self.logging_active = False
        self.status_label.config(text="Status: Logging OFF", fg="red")
    
    def clear_logs(self):
        """Clear all logs"""
        if messagebox.askyesno("Confirm", "Are you sure you want to clear all logs?"):
            self.log_list.delete(0, tk.END)
            self.key_count = 0
            self.update_stats()
    
    def save_logs(self):
        """Save logs with file format selection"""
        if self.log_list.size() == 0:
            messagebox.showwarning("Warning", "No logs to save!")
            return
        
        formats = [("Text File", "*.txt"), ("JSON File", "*.json"), ("CSV File", "*.csv")]
        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=formats,
            initialdir=str(Path.home() / "Desktop")
        )
        
        if not file_path:
            return
        
        try:
            os.makedirs(os.path.dirname(file_path) or ".", exist_ok=True)
            logs = list(self.log_list.get(0, tk.END))
            
            if file_path.endswith(".json"):
                self._save_as_json(file_path, logs)
            elif file_path.endswith(".csv"):
                self._save_as_csv(file_path, logs)
            else:
                self._save_as_txt(file_path, logs)
            
            messagebox.showinfo("Success", f"Logs saved to:\n{file_path}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save logs:\n{str(e)}")
    
    def _save_as_txt(self, file_path, logs):
        """Save logs as text file"""
        with open(file_path, "w") as f:
            f.write(f"Keystroke Log - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("=" * 50 + "\n\n")
            for log in logs:
                f.write(log + "\n")
    
    def _save_as_json(self, file_path, logs):
        """Save logs as JSON file"""
        data = {
            "timestamp": datetime.now().isoformat(),
            "total_keystrokes": len(logs),
            "keystrokes": logs
        }
        with open(file_path, "w") as f:
            json.dump(data, f, indent=2)
    
    def _save_as_csv(self, file_path, logs):
        """Save logs as CSV file"""
        with open(file_path, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Time", "Key"])
            for log in logs:
                parts = log.split(" → ")
                if len(parts) == 2:
                    writer.writerow(parts)
    
    def search_logs(self):
        """Search logs for specific key"""
        search_term = self.search_var.get().lower()
        if not search_term:
            self._clear_selection()
            return
        
        self._clear_selection()
        for i in range(self.log_list.size()):
            if search_term in self.log_list.get(i).lower():
                self.log_list.selection_set(i)
                self.log_list.see(i)
    
    def _clear_selection(self):
        """Clear all selections in log list"""
        self.log_list.selection_clear(0, tk.END)
    
    def copy_selected(self):
        """Copy selected logs to clipboard"""
        try:
            selected = self.log_list.curselection()
            if not selected:
                messagebox.showinfo("Info", "Please select logs to copy")
                return
            
            text_to_copy = "\n".join([self.log_list.get(i) for i in selected])
            self.root.clipboard_clear()
            self.root.clipboard_append(text_to_copy)
            messagebox.showinfo("Success", f"Copied {len(selected)} log(s) to clipboard")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to copy:\n{str(e)}")
    
    def update_stats(self):
        """Update statistics display"""
        if self.logging_active:
            elapsed = datetime.now() - self.start_time
            elapsed_str = str(elapsed).split('.')[0]
        else:
            elapsed_str = "Stopped"
        
        stats_text = f"Total Keys: {self.key_count} | Session Time: {elapsed_str} | Status: {'ON' if self.logging_active else 'OFF'}"
        self.stats_label.config(text=stats_text)
    
    def on_closing(self):
        """Handle window closing"""
        if messagebox.askokcancel("Quit", "Do you want to close the application?"):
            self.root.destroy()

    
    def setup_ui(self):
        """Setup the user interface with tabbed interface"""
        # Header
        header = tk.Label(
            self.root,
            text="🔐 Advanced Keylogger & Cybersecurity Awareness Project",
            font=("Segoe UI", 16, "bold"),
            bg="#0b1c2d",
            fg="#00ff00",
            pady=12
        )
        header.pack(fill="x")
        
        # Create Notebook (Tabs)
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Tab 1: Keylogger Demo
        self.setup_tab_demo(notebook)
        
        # Tab 2: How It Works
        self.setup_tab_how_it_works(notebook)
        
        # Tab 3: Security Threats
        self.setup_tab_security_threats(notebook)
        
        # Tab 4: Prevention Methods
        self.setup_tab_prevention(notebook)
        
        # Tab 5: Statistics
        self.setup_tab_statistics(notebook)
        
        # Footer
        footer = tk.Label(
            self.root,
            text="⚠️ Educational Use Only | Never use for unauthorized purposes | Unauthorized logging is ILLEGAL",
            bg="#0b1c2d",
            fg="#ffaa00",
            font=("Segoe UI", 9, "bold"),
            pady=10
        )
        footer.pack(fill="x")
    
    def setup_tab_demo(self, notebook):
        """Tab 1: Keylogger Demo"""
        frame = ttk.Frame(notebook)
        notebook.add(frame, text="🎯 Keystroke Demo")
        
        container = tk.Frame(frame, bg="white")
        container.pack(fill="both", expand=True, padx=15, pady=15)
        
        # Title
        title = tk.Label(container, text="Keystroke Logging Demonstration", font=("Segoe UI", 14, "bold"), bg="white")
        title.pack(anchor="w", pady=(0, 10))
        
        # Objective
        obj_text = """🎯 OBJECTIVE:
This demo captures keystrokes ONLY within the designated test area below with your explicit consent.

⚠️ ETHICAL NOTICE:
• No background system-wide logging is performed
• No data is sent to remote servers
• Logging is restricted to this window only
• You can start/stop logging at any time"""
        
        obj_label = tk.Label(container, text=obj_text, bg="#f0f0f0", justify="left", font=("Segoe UI", 9), padx=10, pady=10)
        obj_label.pack(fill="x", pady=(0, 10))
        
        # Input Section
        input_label = tk.Label(container, text="⌨️ Type Here to Capture Keystrokes:", font=("Segoe UI", 11, "bold"), bg="white")
        input_label.pack(anchor="w", pady=(10, 5))
        
        self.text_box = tk.Text(container, height=5, font=("Consolas", 11), bg="#f9f9f9")
        self.text_box.pack(fill="x", pady=(0, 10))
        self.text_box.bind("<Key>", self.log_key)
        
        # Search Section
        search_frame = tk.Frame(container, bg="white")
        search_frame.pack(fill="x", pady=8)
        
        search_label = tk.Label(search_frame, text="🔍 Search Logs:", font=("Segoe UI", 10, "bold"), bg="white")
        search_label.pack(side="left", padx=(0, 10))
        
        self.search_var = tk.StringVar()
        self.search_var.trace("w", lambda *args: self.search_logs())
        search_entry = tk.Entry(search_frame, textvariable=self.search_var, font=("Segoe UI", 10), width=30)
        search_entry.pack(side="left", fill="x", expand=True)
        
        # Log Section
        log_label = tk.Label(container, text="📝 Live Keystroke Log:", font=("Segoe UI", 11, "bold"), bg="white")
        log_label.pack(anchor="w", pady=(10, 5))
        
        log_frame = tk.Frame(container, bg="white")
        log_frame.pack(fill="both", expand=True, pady=5)
        
        scrollbar = ttk.Scrollbar(log_frame)
        scrollbar.pack(side="right", fill="y")
        
        self.log_list = tk.Listbox(
            log_frame,
            yscrollcommand=scrollbar.set,
            font=("Consolas", 10),
            selectmode=tk.EXTENDED,
            height=12
        )
        self.log_list.pack(fill="both", expand=True)
        
        scrollbar.config(command=self.log_list.yview)
        
        # Control Buttons
        btn_frame = tk.Frame(container, bg="white")
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="▶ Start", command=self.start_logging, bg="#2ecc71", fg="white", width=10, font=("Segoe UI", 10)).grid(row=0, column=0, padx=4)
        tk.Button(btn_frame, text="⏸ Stop", command=self.stop_logging, bg="#e74c3c", fg="white", width=10, font=("Segoe UI", 10)).grid(row=0, column=1, padx=4)
        tk.Button(btn_frame, text="🧹 Clear", command=self.clear_logs, bg="#f39c12", fg="white", width=10, font=("Segoe UI", 10)).grid(row=0, column=2, padx=4)
        tk.Button(btn_frame, text="💾 Save", command=self.save_logs, bg="#3498db", fg="white", width=10, font=("Segoe UI", 10)).grid(row=0, column=3, padx=4)
        tk.Button(btn_frame, text="📋 Copy", command=self.copy_selected, bg="#9b59b6", fg="white", width=10, font=("Segoe UI", 10)).grid(row=0, column=4, padx=4)
        
        # Status
        status_frame = tk.Frame(container, bg="white")
        status_frame.pack(fill="x", pady=8)
        
        self.status_label = tk.Label(
            status_frame,
            text="Status: Logging ON",
            fg="green",
            bg="white",
            font=("Segoe UI", 10, "bold")
        )
        self.status_label.pack(side="left")
        
        self.stats_label = tk.Label(
            status_frame,
            text="Total Keys: 0 | Session Time: 0:00:00 | Status: ON",
            fg="#333333",
            bg="white",
            font=("Segoe UI", 9)
        )
        self.stats_label.pack(side="right", fill="x", expand=True, padx=(10, 0))
    
    def setup_tab_how_it_works(self, notebook):
        """Tab 2: How Keyloggers Work"""
        frame = ttk.Frame(notebook)
        notebook.add(frame, text="🔧 How It Works")
        
        container = tk.Frame(frame, bg="white")
        container.pack(fill="both", expand=True, padx=15, pady=15)
        
        # Title
        title = tk.Label(container, text="How Keyloggers Work", font=("Segoe UI", 14, "bold"), bg="white")
        title.pack(anchor="w", pady=(0, 15))
        
        # Content
        content = scrolledtext.ScrolledText(
            container,
            height=20,
            font=("Segoe UI", 10),
            bg="#f9f9f9",
            wrap=tk.WORD
        )
        content.pack(fill="both", expand=True)
        
        how_it_works = """🎯 KEYSTROKE LOGGING MECHANISM:
═══════════════════════════════════════════════════════════════

1. EVENT CAPTURE:
   • Operating systems generate keyboard events when keys are pressed
   • APIs like Windows GetAsyncKeyState() or Linux /dev/input capture these events
   • Event listeners intercept key presses before they reach their intended applications

2. DATA COLLECTION:
   • Each keystroke is captured with metadata (timestamp, key pressed, window context)
   • Special keys (Enter, Backspace, Tab) are recorded separately
   • Character sequences form readable text that can be analyzed

3. STORAGE METHODS:
   • In-memory logging (temporary, fast)
   • File-based logging (persistent, larger storage)
   • Database storage (organized, encrypted optional)
   • Cloud/Remote transmission (accessible from anywhere)

4. INFORMATION TYPES CAPTURED:
   • Usernames and email addresses
   • Passwords and PINs
   • Search queries and browsing habits
   • Personal messages and communications
   • Financial information (credit cards, bank details)
   • Medical records and sensitive documents

5. TRANSMISSION VECTORS:
   • Software keyloggers (installed programs)
   • Hardware keyloggers (physical devices)
   • Browser extensions (malicious plugins)
   • System-level malware (kernel drivers)
   • Network interception (Man-in-the-Middle attacks)

6. DETECTION CHALLENGES:
   • Many operate silently without user notification
   • Can persist across system reboots
   • May hide in legitimate system processes
   • Difficult to detect without specialized tools

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💡 REAL-WORLD SCENARIOS:
   ✓ Workplace monitoring (legitimate use with disclosure)
   ✓ Law enforcement investigations (with warrants)
   ✗ Identity theft and fraud
   ✗ Corporate espionage
   ✗ Personal data theft
   ✗ Unauthorized surveillance"""
        
        content.insert(tk.END, how_it_works)
        content.config(state=tk.DISABLED)
    
    def setup_tab_security_threats(self, notebook):
        """Tab 3: Security Threats"""
        frame = ttk.Frame(notebook)
        notebook.add(frame, text="⚠️ Security Threats")
        
        container = tk.Frame(frame, bg="white")
        container.pack(fill="both", expand=True, padx=15, pady=15)
        
        title = tk.Label(container, text="Threats & Attack Scenarios", font=("Segoe UI", 14, "bold"), bg="white")
        title.pack(anchor="w", pady=(0, 15))
        
        content = scrolledtext.ScrolledText(
            container,
            height=20,
            font=("Segoe UI", 10),
            bg="#ffe6e6",
            wrap=tk.WORD
        )
        content.pack(fill="both", expand=True)
        
        threats = """🚨 MAJOR CYBERSECURITY THREATS FROM KEYLOGGERS:
═══════════════════════════════════════════════════════════════

1. IDENTITY THEFT:
   • Attackers capture usernames and passwords
   • Access personal accounts and financial systems
   • Impersonate victims for fraudulent transactions
   • Financial loss: Average $5,000+ per victim

2. FINANCIAL FRAUD:
   • Credit card and banking credentials stolen
   • Unauthorized transactions and withdrawals
   • Account takeover and fund transfers
   • Investment and insurance fraud

3. CORPORATE ESPIONAGE:
   • Competitors steal business strategies and plans
   • Intellectual property theft (patents, designs)
   • Trade secrets and confidential data leaks
   • Loss of competitive advantage and revenue

4. PERSONAL PRIVACY VIOLATION:
   • Access to private messages and emails
   • Exposure of intimate conversations
   • Blackmail and harassment risks
   • Emotional and psychological harm

5. CREDENTIAL HARVESTING:
   • Multi-account compromise (reused passwords)
   • Email account takeover
   • Social media account hijacking
   • Access to multiple services and platforms

6. COMPLIANCE VIOLATIONS:
   • GDPR (General Data Protection Regulation) breaches
   • HIPAA (Healthcare Privacy) violations
   • PCI-DSS (Payment Card Industry) non-compliance
   • Legal penalties and lawsuits

📊 IMPACT STATISTICS:
   • 81% of data breaches use compromised credentials
   • Keyloggers account for 25% of malware infections
   • Average cost of data breach: $4.29 million (2024)
   • Recovery time: 6-12 months for organizations

⚖️ LEGAL CONSEQUENCES:
   • Federal Computer Fraud and Abuse Act (CFAA)
   • State-level wiretapping and privacy laws
   • Up to 10 years imprisonment
   • Fines exceeding $1 million
   • Civil liability for damages"""
        
        content.insert(tk.END, threats)
        content.config(state=tk.DISABLED)
    
    def setup_tab_prevention(self, notebook):
        """Tab 4: Prevention Methods"""
        frame = ttk.Frame(notebook)
        notebook.add(frame, text="🛡️ Prevention Methods")
        
        container = tk.Frame(frame, bg="white")
        container.pack(fill="both", expand=True, padx=15, pady=15)
        
        title = tk.Label(container, text="Defense Strategies & Cybersecurity Mechanisms", font=("Segoe UI", 14, "bold"), bg="white")
        title.pack(anchor="w", pady=(0, 15))
        
        content = scrolledtext.ScrolledText(
            container,
            height=20,
            font=("Segoe UI", 10),
            bg="#e6ffe6",
            wrap=tk.WORD
        )
        content.pack(fill="both", expand=True)
        
        prevention = """🛡️ DEFENSE MECHANISMS & PREVENTION STRATEGIES:
═══════════════════════════════════════════════════════════════

1. ANTIVIRUS & ANTI-MALWARE SOFTWARE:
   ✓ Scans for known keylogger signatures
   ✓ Behavioral analysis to detect suspicious activity
   ✓ Real-time protection and quarantine
   ✓ Regular database updates
   Popular tools: Norton, McAfee, Avast, Windows Defender

2. OPERATING SYSTEM SECURITY:
   ✓ Windows Defender (built-in protection)
   ✓ User Account Control (UAC) prevents privilege escalation
   ✓ Regular security patches and updates
   ✓ Code integrity and driver verification
   ✓ Secure Boot mechanisms

3. SECURE INPUT METHODS:
   ✓ Virtual keyboards (on-screen input)
   ✓ Password managers with encryption
   ✓ Biometric authentication (fingerprint, face recognition)
   ✓ Hardware security keys (YubiKey, etc.)
   ✓ Two-Factor Authentication (2FA)

4. USER AWARENESS & EDUCATION:
   ✓ Never download from untrusted sources
   ✓ Verify software authenticity before installation
   ✓ Use strong, unique passwords
   ✓ Enable automatic updates
   ✓ Regular backup of important data
   ✓ Be cautious of phishing emails and links

5. NETWORK SECURITY:
   ✓ Use VPNs for encrypted communication
   ✓ Secure Wi-Fi connections (WPA3 encryption)
   ✓ Firewall configuration
   ✓ Network monitoring and anomaly detection

6. ENCRYPTION TECHNOLOGIES:
   ✓ End-to-end encryption (messaging apps)
   ✓ TLS/SSL for web communications
   ✓ Full-disk encryption (BitLocker, FileVault)
   ✓ Password hashing and salting
   ✓ Encrypted email communications

7. SYSTEM MONITORING:
   ✓ Process monitoring tools
   ✓ File integrity checking
   ✓ System log analysis
   ✓ Network traffic analysis

✅ PERSONAL SECURITY CHECKLIST:
☐ Run antivirus scans weekly
☐ Update all software regularly
☐ Use strong passwords (12+ characters)
☐ Enable 2FA on important accounts
☐ Monitor financial accounts regularly
☐ Back up important data
☐ Use VPN on public networks
☐ Avoid suspicious email attachments"""
        
        content.insert(tk.END, prevention)
        content.config(state=tk.DISABLED)
    
    def setup_tab_statistics(self, notebook):
        """Tab 5: Statistics & Analysis"""
        frame = ttk.Frame(notebook)
        notebook.add(frame, text="📊 Statistics")
        
        container = tk.Frame(frame, bg="white")
        container.pack(fill="both", expand=True, padx=15, pady=15)
        
        title = tk.Label(container, text="Keystroke Logging Statistics & Cybersecurity Data", font=("Segoe UI", 14, "bold"), bg="white")
        title.pack(anchor="w", pady=(0, 15))
        
        # Statistics Frame
        stats_frame = tk.Frame(container, bg="#f0f0f0", relief="sunken", bd=2)
        stats_frame.pack(fill="x", pady=10)
        
        tk.Label(stats_frame, text="📈 Session Statistics", font=("Segoe UI", 12, "bold"), bg="#f0f0f0").pack(anchor="w", padx=10, pady=(10, 5))
        
        # Create labels for statistics
        stats_data = [
            ("total_keys", "Total Keystrokes Captured:", "0"),
            ("session_time", "Total Session Time:", "0:00:00"),
            ("avg_keys", "Average Keys/Minute:", "0"),
            ("unique_keys", "Unique Keys Pressed:", "0"),
            ("common_key", "Most Common Key:", "N/A"),
        ]
        
        for key, label, value in stats_data:
            stat_label = tk.Label(stats_frame, text=f"{label} {value}", font=("Segoe UI", 10), bg="#f0f0f0", justify="left")
            stat_label.pack(anchor="w", padx=20, pady=3)
            self.stat_frames[key] = stat_label
        
        # Analysis Section
        analysis_frame = tk.Frame(container, bg="white")
        analysis_frame.pack(fill="both", expand=True, pady=15)
        
        tk.Label(analysis_frame, text="📋 Global Cybersecurity Statistics & Awareness", font=("Segoe UI", 12, "bold"), bg="white").pack(anchor="w", pady=(0, 10))
        
        # Analysis text
        analysis_text = scrolledtext.ScrolledText(
            analysis_frame,
            height=15,
            font=("Segoe UI", 9),
            bg="#f9f9f9",
            wrap=tk.WORD
        )
        analysis_text.pack(fill="both", expand=True)
        
        analysis_content = """📊 GLOBAL THREAT LANDSCAPE & STATISTICS (2024):
═════════════════════════════════════════════════════════════════

BREACH & ATTACK STATISTICS:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
 • 60% of security breaches involve compromised credentials
 • Keyloggers present in 25% of malware infections
 • Average data breach cost: $4.29 million
 • Time to discover breach: 280 days (on average)
 • Recovery time: 6-12 months for organizations

TOP ATTACK METHODS:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
 ▪ Malware & Trojans: 35%
 ▪ Phishing & Social Engineering: 30%
 ▪ Credential Theft: 20%
 ▪ Weak Passwords: 15%

VULNERABLE SECTORS:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
 ▪ Financial Services: 43% breach rate
 ▪ Healthcare: 37% breach rate
 ▪ Education: 28% breach rate
 ▪ Small Businesses: 60% breach rate

PASSWORD VULNERABILITY FACTORS:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
 ▪ Reused passwords: 91% of employees
 ▪ Writing passwords down: 23% of users
 ▪ Sharing credentials: 51% at least once
 ▪ Never changed passwords: 45% of accounts

🎯 KEY TAKEAWAYS FROM THIS DEMONSTRATION:
───────────────────────────────────────────
This tool shows how quickly and easily sensitive data can be
captured in a target-rich environment. In real attacks, this
same technology could harvest credentials, financial data,
and personal information within minutes.

REMEMBER: This information is for EDUCATIONAL purposes only.
Unauthorized keylogging is ILLEGAL and comes with severe
criminal and civil penalties."""
        
        analysis_text.insert(tk.END, analysis_content)
        analysis_text.config(state=tk.DISABLED)
        
        # Refresh button
        tk.Button(container, text="🔄 Refresh Statistics", command=self.refresh_statistics, 
                  bg="#3498db", fg="white", font=("Segoe UI", 10)).pack(pady=10)
    
    def refresh_statistics(self):
        """Refresh statistics display"""
        if self.log_list.size() > 0:
            logs = list(self.log_list.get(0, tk.END))
            
            # Extract keys
            keys = []
            for log in logs:
                if " → " in log:
                    keys.append(log.split(" → ")[1].strip())
            
            # Calculate statistics
            total_keys = len(keys)
            unique_keys = len(set(keys))
            most_common = max(set(keys), key=keys.count) if keys else "N/A"
            
            elapsed = datetime.now() - self.start_time
            elapsed_str = str(elapsed).split('.')[0]
            
            # Calculate average keys per minute
            total_seconds = elapsed.total_seconds()
            avg_per_min = (total_keys / total_seconds * 60) if total_seconds > 0 else 0
            
            # Update labels
            self.stat_frames['total_keys'].config(text=f"Total Keystrokes Captured: {total_keys}")
            self.stat_frames['session_time'].config(text=f"Total Session Time: {elapsed_str}")
            self.stat_frames['avg_keys'].config(text=f"Average Keys/Minute: {avg_per_min:.1f}")
            self.stat_frames['unique_keys'].config(text=f"Unique Keys Pressed: {unique_keys}")
            self.stat_frames['common_key'].config(text=f"Most Common Key: {most_common}")


# =======================================
# Main Application
# =======================================
if __name__ == "__main__":
    root = tk.Tk()
    app = KeyloggerApp(root)
    root.mainloop()
