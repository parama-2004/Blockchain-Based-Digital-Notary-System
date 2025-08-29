Blockchain-Based Digital Notary System
This project is a simple web-based Digital Notary System that uses a custom blockchain to securely timestamp and verify digital documents. When a user uploads a file, the system generates a unique cryptographic hash (SHA-256) of the file's contents and stores this hash, along with a timestamp, in a block on a persistent blockchain. This creates an immutable and verifiable proof that the document existed in a specific state at a specific time.

🔹 Objectives
Securely timestamp digital documents.

Use cryptographic hashes (SHA-256) to verify document integrity.

Store document proofs on a custom, persistent blockchain.

Allow users to verify documents later by re-uploading them and checking for a hash match on the blockchain.

🔹 Features
User-Friendly Upload: A simple web interface to upload any file for notarization.

SHA-256 Hash Generation: Automatically generates a secure hash for each uploaded file.

Blockchain Storage: Stores the file hash and timestamp in a new block, which is added to the chain.

Document Verification: Allows users to re-upload a file to check if a matching hash exists in the blockchain records, thereby verifying its authenticity and original timestamp.

Persistent Storage: The blockchain is stored in a blockchain.json file, so the data persists across server restarts.

Blockchain Viewer: A dedicated endpoint (/chain) to view the entire blockchain in its raw JSON format.

🔹 Tech Stack
Backend: Python with Flask web framework

Blockchain: Custom Python Blockchain Class

Database: A simple JSON file (data/blockchain.json) for persistent storage.

Frontend: HTML, CSS, JavaScript (for potential future enhancements)

Hashing Algorithm: SHA-256 (from Python's hashlib library)

🔹 File Structure
blockchain-notary/
│
├── app.py                 # Main Flask server with all routes
├── blockchain.py          # The core Blockchain class (create block, hash, validate)
├── utils.py               # Helper functions (e.g., hashing files)
│
├── templates/
│   ├── index.html         # Main UI for uploading & verifying files
│   └── verify.html        # Page to display verification results
│
├── static/
│   └── style.css          # CSS for styling the web interface
│
├── data/
│   └── blockchain.json    # Stores the blockchain data persistently
│
├── temp_uploads/          # Temporary folder for file processing (auto-created)
│
├── README.md              # This project documentation
└── requirements.txt       # Python dependencies

🔹 Setup and Installation
Follow these steps to get the project running on your local machine.

Prerequisites
Python 3.6 or higher

pip (Python package installer)

Installation Steps
Clone the Repository (or Download Files)

If you have Git, clone the repository:

git clone <repository-url>
cd blockchain-notary

Alternatively, download the project files and place them in a folder named blockchain-notary.

Create a Virtual Environment (Recommended)

It's good practice to create a virtual environment to manage project dependencies.

# For macOS/Linux
python3 -m venv venv
source venv/bin/activate

# For Windows
python -m venv venv
.\venv\Scripts\activate

Install Dependencies

Install the required Python packages using the requirements.txt file.

pip install -r requirements.txt

Run the Flask Server

Once the dependencies are installed, you can start the Flask application.

flask run

The server will start, typically on http://127.0.0.1:5000.

Access the Application

Open your web browser and navigate to http://127.0.0.1:5000 to use the Digital Notary System.

🔹 How to Use
Notarize a Document:

On the main page, under "Notarize a Document", click "Choose File".

Select any file from your computer.

Click the "Notarize File" button.

You will see a success message confirming that the file has been added to the blockchain, along with its unique hash.

Verify a Document:

Under "Verify a Document", click "Choose File".

Select the exact same file you previously notarized (or any file you wish to check).

Click the "Verify File" button.

You will be taken to a results page that tells you whether the document was found on the blockchain.

If found, it confirms the document is authentic and displays its notarization timestamp.

If not found, it means the document was never registered or has been modified (even by a single bit).

View the Blockchain:

Click the "View Blockchain Data (JSON)" link at the bottom of the page or navigate to /chain to see the raw data of the entire blockchain.