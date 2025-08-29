import hashlib

def hash_file(filepath):
    """
    Computes the SHA-256 hash of a file.
    Reads the file in chunks to handle large files efficiently.
    
    :param filepath: The path to the file to be hashed.
    :return: The hexadecimal SHA-256 hash string.
    """
    sha256_hash = hashlib.sha256()
    try:
        with open(filepath, "rb") as f:
            # Read and update hash string value in blocks of 4K
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        return sha256_hash.hexdigest()
    except IOError as e:
        print(f"Error reading file {filepath}: {e}")
        return None
