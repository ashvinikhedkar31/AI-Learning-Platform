import os
import uuid
from werkzeug.utils import secure_filename

ALLOWED_EXTENSIONS = {'pdf', 'txt', 'doc', 'docx'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def generate_unique_filename(filename):
    """Generate a unique filename to avoid conflicts"""
    ext = filename.rsplit('.', 1)[1].lower() if '.' in filename else ''
    unique_id = uuid.uuid4().hex
    secure_name = secure_filename(filename.rsplit('.', 1)[0])
    return f"{secure_name}_{unique_id}.{ext}" if ext else f"{secure_name}_{unique_id}"

def ensure_upload_folder(upload_folder):
    """Ensure upload folder exists"""
    if not os.path.exists(upload_folder):
        os.makedirs(upload_folder)

def cleanup_old_files(upload_folder, max_age_hours=24):
    """Clean up files older than specified hours"""
    import time
    from datetime import datetime, timedelta
    
    cutoff_time = datetime.now() - timedelta(hours=max_age_hours)
    
    for filename in os.listdir(upload_folder):
        file_path = os.path.join(upload_folder, filename)
        if os.path.isfile(file_path):
            file_time = datetime.fromtimestamp(os.path.getctime(file_path))
            if file_time < cutoff_time:
                try:
                    os.remove(file_path)
                    print(f"Removed old file: {filename}")
                except Exception as e:
                    print(f"Error removing file {filename}: {e}")