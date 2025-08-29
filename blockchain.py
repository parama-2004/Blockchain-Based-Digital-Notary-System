import datetime
import hashlib
import json
import os

class Blockchain:
    """A simple class for a blockchain."""

    def __init__(self, file_path):
        """
        Constructor for the Blockchain class.
        :param file_path: Path to the JSON file where the blockchain is stored.
        """
        self.chain = []
        self.file_path = file_path
        self.load_chain()

    def load_chain(self):
        """
        Loads the blockchain from a JSON file.
        If the file doesn't exist or the chain is empty, it creates a genesis block.
        """
        try:
            if os.path.exists(self.file_path):
                with open(self.file_path, 'r') as f:
                    # Read content and check if it's not empty to avoid JSONDecodeError
                    file_content = f.read()
                    if file_content:
                        self.chain = json.loads(file_content)

            # If the chain is empty after loading (or file didn't exist), create the genesis block.
            if not self.chain:
                self.create_genesis_block()
                self.save_chain()

        except (IOError, json.JSONDecodeError) as e:
            print(f"Error loading or parsing blockchain file, creating a new one: {e}")
            self.chain = []  # Ensure chain is reset before creating a new one
            self.create_genesis_block()
            self.save_chain()

    def save_chain(self):
        """Saves the blockchain to a JSON file."""
        try:
            with open(self.file_path, 'w') as f:
                json.dump(self.chain, f, indent=4)
        except IOError as e:
            print(f"Error saving blockchain: {e}")

    def create_genesis_block(self):
        """Creates the very first block in the chain."""
        genesis_block = {
            'index': 1,
            'timestamp': str(datetime.datetime.now()),
            'file_hash': 'genesis_hash',
            'previous_hash': '0',
        }
        genesis_block['current_hash'] = self.hash_block(genesis_block)
        self.chain.append(genesis_block)

    def new_block(self, file_hash):
        """
        Creates a new block and adds it to the chain.
        :param file_hash: The hash of the file to be notarized.
        :return: The new block.
        """
        last_block = self.get_last_block()
        new_block = {
            'index': len(self.chain) + 1,
            'timestamp': str(datetime.datetime.now()),
            'file_hash': file_hash,
            'previous_hash': last_block['current_hash'],
        }
        new_block['current_hash'] = self.hash_block(new_block)
        self.chain.append(new_block)
        return new_block

    @staticmethod
    def hash_block(block):
        """
        Hashes a block.
        :param block: The block (dictionary) to be hashed.
        :return: The SHA-256 hash of the block.
        """
        # Ensure the dictionary is ordered to get consistent hashes
        block_string = json.dumps(block, sort_keys=True).encode('utf-8')
        return hashlib.sha256(block_string).hexdigest()

    def get_last_block(self):
        """Returns the last block in the chain."""
        return self.chain[-1]

    def find_block_by_hash(self, file_hash):
        """
        Finds a block in the blockchain by the file hash.
        :param file_hash: The hash of the file to search for.
        :return: The block if found, otherwise None.
        """
        for block in self.chain:
            if block['file_hash'] == file_hash:
                return block
        return None

    def is_chain_valid(self):
        """
        Determines if the blockchain is valid.
        Checks hashes and links between blocks.
        :return: True if valid, False otherwise.
        """
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i-1]

            # 1. Check if the previous_hash of the current block matches the hash of the previous block
            if current_block['previous_hash'] != self.hash_block(previous_block):
                return False

            # 2. Re-calculate the hash of the current block and check if it's correct
            # We need to create a temporary block dict without the 'current_hash' field to validate it
            block_to_validate = current_block.copy()
            del block_to_validate['current_hash']
            if self.hash_block(block_to_validate) != current_block['current_hash']:
                 return False

        return True

