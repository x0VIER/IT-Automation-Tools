# 🛠️ IT Automation Tools

<div align="center">

![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)
![Maintenance](https://img.shields.io/badge/maintained-yes-brightgreen.svg)
![Contributions](https://img.shields.io/badge/contributions-welcome-orange.svg)

**A professional collection of Python automation scripts for IT administrators and system engineers**

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Documentation](#-documentation) • [Contributing](#-contributing)

</div>

---

## 📋 Overview

IT Automation Tools is a curated collection of production-ready Python scripts designed to streamline common IT operations. Built with enterprise environments in mind, these tools help system administrators automate repetitive tasks, improve efficiency, and maintain system health across multiple platforms.

## ✨ Features

### 🗂️ File Organization
Automatically categorize and organize files into structured folders based on file type, reducing clutter and improving file management workflows.

### 🌐 Network Scanning
Discover active devices on your local network with intelligent host detection and basic port scanning capabilities for network inventory and security auditing.

### 💾 Automated Backups
Create timestamped backups of critical directories with configurable retention policies, ensuring data protection and disaster recovery readiness.

### 🧹 System Cleanup
Free up disk space by safely removing temporary files, cache directories, and system clutter on Windows, Linux, and macOS platforms.

## 🚀 Installation

### Prerequisites

- Python 3.7 or higher
- pip package manager
- Administrator/root privileges (for certain operations)

### Quick Start

```bash
# Clone the repository
git clone https://github.com/x0VIER/IT-Automation-Tools.git

# Navigate to the project directory
cd IT-Automation-Tools

# Install required dependencies (if any)
pip install -r requirements.txt
```

## 📖 Usage

All scripts are standalone and can be executed directly. Each tool includes built-in logging for audit trails and troubleshooting.

### File Organizer

Organize files in any directory by automatically sorting them into categorized subfolders.

```bash
python3 file_organizer.py
```

**Supported Categories:**
- Images (jpg, png, gif, bmp, tiff, webp)
- Documents (pdf, docx, txt, xlsx, pptx)
- Videos (mp4, mov, avi, mkv)
- Audio (mp3, wav, aac, flac)
- Archives (zip, rar, 7z, tar, gz)
- Executables (exe, msi, dmg, app)
- Scripts (py, sh, ps1, bat)

**Example:**
```bash
# Organize files in the current directory
python3 file_organizer.py

# The script will prompt for the directory path
Enter the directory path: /path/to/organize
```

### Network Scanner

Scan your local network to identify active hosts and perform port scanning for security assessments.

```bash
python3 network_scanner.py
```

**Features:**
- Host discovery using ICMP ping
- TCP port scanning
- Service identification
- Network inventory generation

**Example:**
```bash
python3 network_scanner.py
Enter network range (e.g., 192.168.1.0/24): 192.168.1.0/24
```

### Backup Script

Create timestamped backups of important directories with automated retention management.

```bash
python3 backup_script.py
```

**Features:**
- Timestamped backup naming
- Directory tree preservation
- Error handling and logging
- Cross-platform compatibility

**Example:**
```bash
python3 backup_script.py
Enter the source directory path: /home/user/documents
Enter the destination directory path: /backup/location
```

### System Cleaner

Safely remove temporary files and free up disk space across multiple operating systems.

```bash
python3 system_cleaner.py
```

**Cleans:**
- Temporary files and directories
- System cache
- Browser cache (optional)
- Log files (with retention)
- Thumbnail cache

**Example:**
```bash
# Run with default settings
python3 system_cleaner.py

# Review what will be cleaned before proceeding
```

## 📚 Documentation

### Script Details

| Script | Purpose | Platform Support | Requires Admin |
|--------|---------|------------------|----------------|
| `file_organizer.py` | File categorization and organization | All | No |
| `network_scanner.py` | Network discovery and port scanning | All | Yes (for ICMP) |
| `backup_script.py` | Directory backup with timestamps | All | Depends on target |
| `system_cleaner.py` | Temporary file cleanup | Windows, Linux, macOS | Yes |

### Logging

All scripts implement professional logging with the following levels:
- **INFO**: Normal operations and progress updates
- **WARNING**: Non-critical issues that don't stop execution
- **ERROR**: Critical errors that prevent operation completion

Logs are displayed in the console with clear formatting for easy monitoring.

## 🔒 Security Considerations

- Always review scripts before running with elevated privileges
- Test in a non-production environment first
- Backup critical data before running cleanup operations
- Use network scanning tools responsibly and only on authorized networks
- Review file organization results before deleting original files

## 🛠️ Requirements

```
Python 3.7+
```

Additional dependencies are minimal and use standard library modules for maximum compatibility.

## 🤝 Contributing

Contributions are welcome and appreciated! Here's how you can help:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/AmazingFeature`)
3. **Commit** your changes (`git commit -m 'Add some AmazingFeature'`)
4. **Push** to the branch (`git push origin feature/AmazingFeature`)
5. **Open** a Pull Request

### Contribution Ideas

- Add new automation scripts for common IT tasks
- Improve error handling and edge cases
- Add configuration file support
- Create GUI wrappers for scripts
- Improve cross-platform compatibility
- Add unit tests and CI/CD pipelines

## 📝 License

This project is licensed under the MIT License - see the [LICENSE.md](LICENSE.md) file for details.

## 🙏 Acknowledgments

- Built for IT professionals by IT professionals
- Inspired by real-world automation needs in enterprise environments
- Community-driven development and continuous improvement

## 📧 Support

If you encounter any issues or have questions:
- Open an issue on GitHub
- Check existing issues for solutions
- Contribute improvements via pull requests

---

<div align="center">

**Made with ❤️ for the IT community**

⭐ Star this repository if you find it helpful!

</div>
