import os
import json
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, jsonify, flash

from blockchain import Blockchain
from utils import hash_file

# --- Configuration ---
UPLOAD_FOLDER = 'temp_uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# --- App Initialization ---
app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.secret_key = '12345' # Necessary for flash messages

# --- Blockchain Initialization ---
blockchain_data_dir = 'data'
blockchain_file_path = os.path.join(blockchain_data_dir, 'blockchain.json')
if not os.path.exists(blockchain_data_dir):
    os.makedirs(blockchain_data_dir)

blockchain = Blockchain(blockchain_file_path)

# --- Routes ---

@app.route('/', methods=['GET', 'POST'])
def index():
    """
    Main page for uploading a file to be notarized.
    Handles both GET requests to display the page and POST requests to process the upload.
    """
    if request.method == 'POST':
        # Check if a file was uploaded
        if 'file' not in request.files:
            flash('No file part in the request.', 'danger')
            return redirect(request.url)

        file = request.files['file']

        # Check if the user selected a file
        if file.filename == '':
            flash('No file selected.', 'warning')
            return redirect(request.url)

        if file:
            # Save the file temporarily
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(filepath)

            # Hash the file
            file_hash = hash_file(filepath)

            # Add a new block to the blockchain
            blockchain.new_block(file_hash=file_hash)
            blockchain.save_chain()

            # Clean up the uploaded file
            os.remove(filepath)

            flash(f'File "{file.filename}" successfully notarized!', 'success')
            flash(f'File Hash (SHA-256): {file_hash}', 'info')
            return redirect(url_for('index'))

    return render_template('index.html')


@app.route('/verify', methods=['GET', 'POST'])
def verify():
    """
    Page for verifying a document.
    Handles POST requests to check a file's hash against the blockchain.
    """
    if request.method == 'POST':
        if 'file' not in request.files:
            flash('No file part in the request.', 'danger')
            return redirect(request.url)

        file = request.files['file']

        if file.filename == '':
            flash('No file selected.', 'warning')
            return redirect(request.url)

        if file:
            # Save, hash, and remove the temporary file
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(filepath)
            file_hash = hash_file(filepath)
            os.remove(filepath)

            # Find the block in the blockchain
            block = blockchain.find_block_by_hash(file_hash)

            if block:
                verification_result = {
                    'status': 'success',
                    'message': 'Document is authentic and found on the blockchain.',
                    'filename': file.filename,
                    'file_hash': file_hash,
                    'timestamp': block['timestamp'],
                    'block_index': block['index']
                }
            else:
                verification_result = {
                    'status': 'danger',
                    'message': 'Document not found. It may have been tampered with or was never registered.',
                    'filename': file.filename,
                    'file_hash': file_hash,
                }
            return render_template('verify.html', result=verification_result)

    # For GET request, just show the verification page (which is part of index.html now)
    return redirect(url_for('index'))


@app.route('/chain', methods=['GET'])
def get_chain():
    """
    Returns the entire blockchain in JSON format.
    """
    response = {
        'chain': blockchain.chain,
        'length': len(blockchain.chain),
    }
    return jsonify(response), 200

if __name__ == '__main__':
    app.run(debug=True)
