## Blockchain-Based Digital Notary System

A simple web-based Digital Notary System that uses a custom blockchain to securely timestamp and verify digital documents. When a user uploads a file the system generates a SHA-256 hash of the file and stores it with a timestamp in a persistent blockchain (`data/blockchain.json`). Users can later re-upload a file to verify its integrity and original timestamp.

Short description

This repository implements a minimal digital notarization service using Python and Flask. It demonstrates file hashing (SHA-256), basic blockchain storage, and a simple web interface for upload and verification.

Features

- Upload files and notarize their SHA-256 hash on a simple blockchain
- Verify files by comparing hashes against stored blocks
- Persistent JSON storage for the blockchain
- Lightweight Flask-based web UI and JSON API

Tech stack

- Backend: Python + Flask
- Storage: JSON file (`data/blockchain.json`)
- Hashing: SHA-256 (Python `hashlib`)

Quick start

1. Create a virtual environment and install dependencies:

```bash
python -m venv venv
source venv/bin/activate  # or .\\venv\\Scripts\\activate on Windows
pip install -r requirements.txt
```

2. Run the server:

```bash
flask run
```

3. Open `http://127.0.0.1:5000` in your browser to use the UI.

Project structure (example)

```
app.py
blockchain.py
templates/
static/
data/blockchain.json
requirements.txt
```

Contributing

Fork the repo, create a branch, add tests, and open a pull request.

License

Add a LICENSE file or specify a license here (e.g., MIT).

