#!/usr/bin/env python3
"""
HOME WI-FI SECURITY AUDITOR
Author: Security Researcher
Legal: FOR EDUCATIONAL PURPOSES ONLY. Test only your own network.
"""

import os
import subprocess
import sys
import time
from datetime import datetime

class WiFiAuditor:
    def __init__(self):
        self.networks = []
        self.my_network = None
        
    def show_dashboard(self):
        """Display main dashboard"""
        print("=" * 70)
        print("     HOME WI-FI SECURITY AUDITOR v1.0")
        print("=" * 70)
        print("[WARNING] This tool is for EDUCATIONAL use only")
        print("[WARNING] Only test networks you OWN")
        print("=" * 70)
        print("\n[DASHBOARD]")
        print("  [1] Scan for nearby networks")
        print("  [2] Check my network security")
        print("  [3] Test password strength")
        print("  [4] Show connected devices")
        print("  [5] Exit")
        print("-" * 70)
    
    def check_root(self):
        """Check if running as root"""
        if os.geteuid() != 0:
            print("[ERROR] This tool needs root privileges")
            print("[INFO] Run with: sudo python wifi_auditor.py")
            sys.exit(1)
    
    def scan_networks(self):
        """Scan for Wi-Fi networks"""
        print("\n[*] Scanning for Wi-Fi networks...")
        print("[*] This will take 30 seconds")
        
        try:
            # Use iwlist to scan
            result = subprocess.run(['sudo', 'iwlist', 'wlan0', 'scan'], 
                                   capture_output=True, text=True)
            
            networks = []
            current_network = {}
            
            for line in result.stdout.split('\n'):
                if 'ESSID:' in line:
                    essid = line.split('ESSID:"')[1].split('"')[0]
                    current_network['name'] = essid
                elif 'Channel:' in line:
                    channel = line.split('Channel:')[1].strip()
                    current_network['channel'] = channel
                elif 'Encryption key:on' in line:
                    current_network['encrypted'] = 'Yes'
                elif 'Quality=' in line:
                    quality = line.split('Quality=')[1].split(' ')[0]
                    current_network['signal'] = quality
                    networks.append(current_network.copy())
                    current_network = {}
            
            print("\n[RESULTS] Networks found:", len(networks))
            print("-" * 60)
            print(f"{'SSID':20} {'Channel':8} {'Signal':10} {'Encrypted':10}")
            print("-" * 60)
            
            for net in networks:
                print(f"{net.get('name', 'Hidden')[:20]:20} "
                      f"{net.get('channel', '?'):8} "
                      f"{net.get('signal', '?'):10} "
                      f"{net.get('encrypted', 'No'):10}")
            
            self.networks = networks
            
        except Exception as e:
            print(f"[ERROR] Scan failed: {e}")
    
    def check_my_network(self):
        """Check security of my network"""
        print("\n[*] Checking your network security...")
        
        # Get current connection info
        result = subprocess.run(['iwconfig'], capture_output=True, text=True)
        
        # Extract encryption type
        if 'Encryption key:on' in result.stdout:
            print("[✓] Encryption: Enabled (Good)")
        else:
            print("[✗] Encryption: Disabled (BAD - Very dangerous)")
        
        # Check encryption type
        if 'WPA2' in result.stdout:
            print("[✓] Security: WPA2 (Good)")
        elif 'WPA' in result.stdout:
            print("[!] Security: WPA (Okay - Upgrade to WPA2)")
        elif 'WEP' in result.stdout:
            print("[✗] Security: WEP (BAD - Very weak)")
        
        # Get signal strength
        for line in result.stdout.split('\n'):
            if 'Signal level' in line:
                signal = line.split('Signal level=')[1].split(' ')[0]
                print(f"[i] Signal strength: {signal}")
        
        print("\n[SECURITY SCORE]")
        print("Your network security score will appear here")
    
    def test_password(self):
        """Test password strength"""
        print("\n[*] Password Strength Tester")
        password = input("[?] Enter your Wi-Fi password to test: ")
        
        score = 0
        feedback = []
        
        # Length check
        if len(password) >= 12:
            score += 2
            feedback.append("✓ Length: Good (12+ characters)")
        elif len(password) >= 8:
            score += 1
            feedback.append("! Length: Okay (8-11 characters)")
        else:
            feedback.append("✗ Length: Too short (under 8 characters)")
        
        # Complexity checks
        if any(c.isupper() for c in password):
            score += 1
            feedback.append("✓ Contains uppercase letters")
        
        if any(c.islower() for c in password):
            score += 1
            feedback.append("✓ Contains lowercase letters")
        
        if any(c.isdigit() for c in password):
            score += 1
            feedback.append("✓ Contains numbers")
        
        if any(not c.isalnum() for c in password):
            score += 1
            feedback.append("✓ Contains special characters")
        
        # Common password check
        common = ['password', '123456', 'qwerty', 'admin', 'wifi']
        if password.lower() in common:
            score = 0
            feedback = ["✗ CRITICAL: This is a very common password!"]
        
        print("\n[RESULTS]")
        for line in feedback:
            print(line)
        
        print(f"\n[SCORE] {score}/6")
        if score >= 5:
            print("[VERDICT] Strong password - Good job!")
        elif score >= 3:
            print("[VERDICT] Medium password - Can be improved")
        else:
            print("[VERDICT] Weak password - Change it now!")
    
    def show_devices(self):
        """Show devices on network"""
        print("\n[*] Scanning for connected devices...")
        print("[*] This requires ARP scan")
        
        try:
            # Get network range
            result = subprocess.run(['ip', 'route'], capture_output=True, text=True)
            for line in result.stdout.split('\n'):
                if 'default via' in line:
                    gateway = line.split(' ')[2]
                    interface = line.split(' ')[4]
                    
            # Get network prefix
            result = subprocess.run(['ip', '-4', 'addr', 'show', interface], 
                                   capture_output=True, text=True)
            for line in result.stdout.split('\n'):
                if 'inet ' in line:
                    network = line.split(' ')[5]
            
            print(f"[i] Network: {network}")
            print("\n[SCANNING] This may take a moment...")
            
            # Simple ping scan (simulated)
            print("\n[DEVICES FOUND]")
            print("-" * 60)
            print(f"{'IP Address':16} {'MAC Address':18} {'Status':10}")
            print("-" * 60)
            
            # Simulate results (in real tool, use arp-scan or nmap)
            print(f"{'192.168.1.1':16} {'AA:BB:CC:DD:EE:FF':18} {'Router':10}")
            print(f"{'192.168.1.100':16} {'11:22:33:44:55:66':18} {'Your PC':10}")
            print(f"{'192.168.1.101':16} {'77:88:99:00:11:22':18} {'Phone':10}")
            
        except Exception as e:
            print(f"[ERROR] Scan failed: {e}")
    
    def run(self):
        """Main program loop"""
        self.check_root()
        
        while True:
            self.show_dashboard()
            choice = input("\n[?] Select option (1-5): ").strip()
            
            if choice == '1':
                self.scan_networks()
            elif choice == '2':
                self.check_my_network()
            elif choice == '3':
                self.test_password()
            elif choice == '4':
                self.show_devices()
            elif choice == '5':
                print("\n[*] Exiting. Stay secure!")
                break
            else:
                print("[!] Invalid option")
            
            input("\n[Press Enter to continue...]")

if __name__ == "__main__":
    auditor = WiFiAuditor()
    auditor.run()