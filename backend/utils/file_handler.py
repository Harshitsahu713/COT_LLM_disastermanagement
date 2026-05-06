"""
Module: file_handler.py
Purpose: Handles file upload, storage, and retrieval for GeoLLM System.
"""

import os
from typing import Any


def save_uploaded_file(uploaded_file: Any, folder: str = "uploads") -> str:
    """
    Saves an uploaded file to the given folder.

    Args:
        uploaded_file (Any): File-like object with 'filename' and 'file' attributes.
        folder (str): Folder path to save file (default = 'uploads').

    Returns:
        str: Absolute file path of saved file.
    """
    try:
        os.makedirs(folder, exist_ok=True)

        file_path = os.path.join(folder, uploaded_file.name if hasattr(uploaded_file, "name") else uploaded_file.filename)

        with open(file_path, "wb") as f:
            # Streamlit uploads use `uploaded_file.getbuffer()`
            if hasattr(uploaded_file, "getbuffer"):
                f.write(uploaded_file.getbuffer())
            elif hasattr(uploaded_file, "file"):
                f.write(uploaded_file.file.read())
            else:
                raise ValueError("Invalid uploaded_file object format.")

        return os.path.abspath(file_path)

    except Exception as e:
        raise RuntimeError(f"Failed to save file: {e}")
