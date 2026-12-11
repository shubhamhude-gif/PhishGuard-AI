# PhishGuard AI - Installation Guide

**Status:** To be completed with platform-specific instructions

This document will contain:
- Detailed installation steps for Windows, Linux, and macOS
- Tesseract OCR installation (platform-specific)
- GPU setup (optional CUDA configuration)
- Troubleshooting common installation issues
- Docker installation (optional)
- Production deployment instructions

---

## Quick Start (Phase 1 Complete)

### Prerequisites
- Python 3.9+ installed
- Git installed

### Installation Steps

1. **Clone Repository**
   ```bash
   git clone https://github.com/yourusername/PhishGuard-AI.git
   cd PhishGuard-AI
   ```

2. **Create Virtual Environment**
   
   **Windows:**
   ```powershell
   python -m venv venv
   venv\Scripts\Activate.ps1
   ```
   
   **Linux/macOS:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install Tesseract OCR**
   
   Instructions pending - will be added in Phase 6.

5. **Configure Application**
   
   Edit `config.yaml` with your settings.

---

More detailed instructions will be added as the project progresses.
