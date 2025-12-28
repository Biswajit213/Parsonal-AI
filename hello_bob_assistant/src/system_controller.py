"""
System Controller - Handles PC control and automation
"""

import os
import subprocess
import psutil
import pyautogui
import time
import webbrowser
from pathlib import Path

class SystemController:
    def __init__(self):
        self.setup_pyautogui()
        self.system_commands = {
            'open': self.open_application,
            'close': self.close_application,
            'minimize': self.minimize_window,
            'maximize': self.maximize_window,
            'volume': self.control_volume,
            'screenshot': self.take_screenshot,
            'search': self.search_files,
            'create': self.create_file_or_folder,
            'delete': self.delete_file_or_folder,
            'system_info': self.get_system_info,
            'processes': self.list_processes,
            'shutdown': self.shutdown_system,
            'restart': self.restart_system,
            'lock': self.lock_system
        }
    
    def setup_pyautogui(self):
        """Configure PyAutoGUI settings"""
        pyautogui.FAILSAFE = True  # Move mouse to corner to abort
        pyautogui.PAUSE = 0.5  # Pause between actions
    
    def is_system_command(self, command):
        """Check if command is a system control command"""
        command_lower = command.lower()
        return any(keyword in command_lower for keyword in self.system_commands.keys())
    
    def execute_command(self, command):
        """Execute system command based on user input"""
        try:
            command_lower = command.lower()
            
            # Determine which command to execute
            for keyword, function in self.system_commands.items():
                if keyword in command_lower:
                    return function(command)
            
            return "I couldn't identify a specific system command in your request."
            
        except Exception as e:
            return f"Error executing system command: {str(e)}"
    
    def open_application(self, command):
        """Open applications"""
        try:
            app_mappings = {
                'notepad': 'notepad.exe',
                'calculator': 'calc.exe',
                'paint': 'mspaint.exe',
                'browser': 'chrome.exe',
                'chrome': 'chrome.exe',
                'firefox': 'firefox.exe',
                'edge': 'msedge.exe',
                'explorer': 'explorer.exe',
                'cmd': 'cmd.exe',
                'powershell': 'powershell.exe',
                'task manager': 'taskmgr.exe'
            }
            
            command_lower = command.lower()
            for app_name, executable in app_mappings.items():
                if app_name in command_lower:
                    subprocess.Popen(executable, shell=True)
                    return f"Opening {app_name}..."
            
            # Try to open by name directly
            words = command_lower.split()
            if 'open' in words:
                app_index = words.index('open') + 1
                if app_index < len(words):
                    app_name = words[app_index]
                    subprocess.Popen(app_name, shell=True)
                    return f"Attempting to open {app_name}..."
            
            return "Please specify which application you'd like to open."
            
        except Exception as e:
            return f"Error opening application: {str(e)}"
    
    def close_application(self, command):
        """Close applications"""
        try:
            # Use Alt+F4 to close current window
            pyautogui.hotkey('alt', 'f4')
            return "Closing current application..."
        except Exception as e:
            return f"Error closing application: {str(e)}"
    
    def minimize_window(self, command):
        """Minimize current window"""
        try:
            pyautogui.hotkey('win', 'down')
            return "Minimizing current window..."
        except Exception as e:
            return f"Error minimizing window: {str(e)}"
    
    def maximize_window(self, command):
        """Maximize current window"""
        try:
            pyautogui.hotkey('win', 'up')
            return "Maximizing current window..."
        except Exception as e:
            return f"Error maximizing window: {str(e)}"
    
    def control_volume(self, command):
        """Control system volume"""
        try:
            if 'up' in command.lower() or 'increase' in command.lower():
                pyautogui.press('volumeup', presses=5)
                return "Volume increased."
            elif 'down' in command.lower() or 'decrease' in command.lower():
                pyautogui.press('volumedown', presses=5)
                return "Volume decreased."
            elif 'mute' in command.lower():
                pyautogui.press('volumemute')
                return "Volume muted/unmuted."
            else:
                return "Please specify: volume up, volume down, or mute."
        except Exception as e:
            return f"Error controlling volume: {str(e)}"
    
    def take_screenshot(self, command):
        """Take a screenshot"""
        try:
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            filename = f"screenshot_{timestamp}.png"
            screenshot = pyautogui.screenshot()
            screenshot.save(filename)
            return f"Screenshot saved as {filename}"
        except Exception as e:
            return f"Error taking screenshot: {str(e)}"
    
    def search_files(self, command):
        """Search for files"""
        try:
            # Open Windows search
            pyautogui.hotkey('win', 's')
            time.sleep(1)
            
            # Extract search term from command
            words = command.lower().split()
            if 'search' in words and 'for' in words:
                search_index = words.index('for') + 1
                if search_index < len(words):
                    search_term = ' '.join(words[search_index:])
                    pyautogui.write(search_term)
                    return f"Searching for '{search_term}'..."
            
            return "Please specify what you'd like to search for."
        except Exception as e:
            return f"Error searching files: {str(e)}"
    
    def create_file_or_folder(self, command):
        """Create files or folders"""
        try:
            if 'folder' in command.lower():
                # Create folder on desktop
                desktop = Path.home() / "Desktop"
                folder_name = "New Folder"
                folder_path = desktop / folder_name
                folder_path.mkdir(exist_ok=True)
                return f"Created folder '{folder_name}' on desktop."
            else:
                # Create text file on desktop
                desktop = Path.home() / "Desktop"
                file_name = "New Document.txt"
                file_path = desktop / file_name
                file_path.touch()
                return f"Created file '{file_name}' on desktop."
        except Exception as e:
            return f"Error creating file/folder: {str(e)}"
    
    def delete_file_or_folder(self, command):
        """Delete files or folders (with confirmation)"""
        return "File deletion requires explicit confirmation for safety. Please specify the exact file path."
    
    def get_system_info(self, command):
        """Get system information"""
        try:
            cpu_percent = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            disk = psutil.disk_usage('/')
            
            info = f"""System Information:
            CPU Usage: {cpu_percent}%
            Memory Usage: {memory.percent}%
            Disk Usage: {disk.percent}%
            Available Memory: {memory.available // (1024**3)} GB"""
            
            return info
        except Exception as e:
            return f"Error getting system info: {str(e)}"
    
    def list_processes(self, command):
        """List running processes"""
        try:
            processes = []
            for proc in psutil.process_iter(['pid', 'name', 'cpu_percent']):
                try:
                    processes.append(proc.info)
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    pass
            
            # Sort by CPU usage and get top 5
            top_processes = sorted(processes, key=lambda x: x['cpu_percent'] or 0, reverse=True)[:5]
            
            result = "Top 5 processes by CPU usage:\n"
            for proc in top_processes:
                result += f"- {proc['name']} (PID: {proc['pid']}, CPU: {proc['cpu_percent']}%)\n"
            
            return result
        except Exception as e:
            return f"Error listing processes: {str(e)}"
    
    def shutdown_system(self, command):
        """Shutdown system (requires confirmation)"""
        return "System shutdown requires explicit confirmation. Say 'confirm shutdown' to proceed."
    
    def restart_system(self, command):
        """Restart system (requires confirmation)"""
        return "System restart requires explicit confirmation. Say 'confirm restart' to proceed."
    
    def lock_system(self, command):
        """Lock the system"""
        try:
            pyautogui.hotkey('win', 'l')
            return "Locking system..."
        except Exception as e:
            return f"Error locking system: {str(e)}"