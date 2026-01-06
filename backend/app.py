from flask import Flask, render_template, request, jsonify, send_file, url_for
from werkzeug.utils import secure_filename
from PIL import Image
import piexif
import qrcode
import os
import uuid
from datetime import datetime, timedelta
import threading
import time
from pathlib import Path
import io
import base64
from stegano import lsb
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = Path(__file__).parent / 'uploads'
app.config['TEMP_FOLDER'] = Path(__file__).parent / 'temp'

# Ensure directories exist
app.config['UPLOAD_FOLDER'].mkdir(exist_ok=True)
app.config['TEMP_FOLDER'].mkdir(exist_ok=True)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp', 'bmp', 'gif'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def cleanup_old_files():
    """Background task to clean up files older than 5 minutes"""
    while True:
        try:
            now = datetime.now()
            for folder in [app.config['UPLOAD_FOLDER'], app.config['TEMP_FOLDER']]:
                for file_path in folder.glob('*'):
                    if file_path.is_file():
                        file_age = now - datetime.fromtimestamp(file_path.stat().st_mtime)
                        if file_age > timedelta(minutes=5):
                            file_path.unlink()
                            logger.info(f"Cleaned up old file: {file_path.name}")
            time.sleep(60)  # Check every minute
        except Exception as e:
            logger.error(f"Cleanup error: {e}")
            time.sleep(60)

# Start cleanup thread
cleanup_thread = threading.Thread(target=cleanup_old_files, daemon=True)
cleanup_thread.start()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/stealth')
def stealth():
    return render_template('stealth.html')

@app.route('/metadata-wiper')
def metadata_wiper():
    return render_template('metadata_wiper.html')

@app.route('/prism-converter')
def prism_converter():
    return render_template('prism_converter.html')

@app.route('/quantum-compress')
def quantum_compress():
    return render_template('quantum_compress.html')

@app.route('/rapid-qr')
def rapid_qr():
    return render_template('rapid_qr.html')

# API Endpoints

@app.route('/api/stealth/encode', methods=['POST'])
def stealth_encode():
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'No image provided'}), 400
        
        file = request.files['image']
        encrypted_message = request.form.get('encrypted_message')
        
        if not file or not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type'}), 400
        
        if not encrypted_message:
            return jsonify({'error': 'No message provided'}), 400
        
        # Generate unique filename
        file_id = str(uuid.uuid4())
        ext = file.filename.rsplit('.', 1)[1].lower()
        input_path = app.config['TEMP_FOLDER'] / f"{file_id}_input.{ext}"
        output_path = app.config['TEMP_FOLDER'] / f"{file_id}_output.png"
        
        # Save uploaded file
        file.save(input_path)
        
        # Convert to PNG if necessary (stegano works best with PNG)
        if ext != 'png':
            img = Image.open(input_path)
            png_path = app.config['TEMP_FOLDER'] / f"{file_id}_converted.png"
            img.save(png_path, 'PNG')
            input_path.unlink()  # Remove original
            input_path = png_path
        
        # Embed encrypted message
        secret = lsb.hide(str(input_path), encrypted_message)
        secret.save(str(output_path))
        
        # Clean up input file
        input_path.unlink()
        
        # Return file info
        return jsonify({
            'success': True,
            'file_id': file_id,
            'download_url': url_for('download_file', file_id=file_id, file_type='output', _external=True)
        })
    
    except Exception as e:
        logger.error(f"Stealth encode error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/stealth/decode', methods=['POST'])
def stealth_decode():
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'No image provided'}), 400
        
        file = request.files['image']
        
        if not file or not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type'}), 400
        
        # Generate unique filename
        file_id = str(uuid.uuid4())
        ext = file.filename.rsplit('.', 1)[1].lower()
        input_path = app.config['TEMP_FOLDER'] / f"{file_id}_decode.{ext}"
        
        # Save uploaded file
        file.save(input_path)
        
        # Extract encrypted message
        try:
            encrypted_message = lsb.reveal(str(input_path))
            input_path.unlink()  # Clean up
            
            if not encrypted_message:
                return jsonify({'error': 'No hidden message found'}), 404
            
            return jsonify({
                'success': True,
                'encrypted_message': encrypted_message
            })
        except Exception as e:
            input_path.unlink()  # Clean up
            return jsonify({'error': 'No hidden message found or corrupted image'}), 404
    
    except Exception as e:
        logger.error(f"Stealth decode error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/metadata-wiper/clean', methods=['POST'])
def clean_metadata():
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'No image provided'}), 400
        
        file = request.files['image']
        
        if not file or not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type'}), 400
        
        # Generate unique filename
        file_id = str(uuid.uuid4())
        ext = file.filename.rsplit('.', 1)[1].lower()
        output_path = app.config['TEMP_FOLDER'] / f"{file_id}_clean.{ext}"
        
        # Open image
        img = Image.open(file.stream)
        
        # Remove EXIF data
        data = list(img.getdata())
        image_without_exif = Image.new(img.mode, img.size)
        image_without_exif.putdata(data)
        
        # Save without metadata
        image_without_exif.save(output_path, quality=95, optimize=True)
        
        return jsonify({
            'success': True,
            'file_id': file_id,
            'download_url': url_for('download_file', file_id=file_id, file_type='clean', _external=True),
            'message': 'All metadata (EXIF, GPS, device info) removed successfully'
        })
    
    except Exception as e:
        logger.error(f"Metadata wiper error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/prism-converter/convert', methods=['POST'])
def convert_format():
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'No image provided'}), 400
        
        file = request.files['image']
        target_format = request.form.get('format', 'png').lower()
        
        if not file or not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type'}), 400
        
        if target_format not in ['png', 'jpg', 'jpeg', 'webp', 'bmp']:
            return jsonify({'error': 'Invalid target format'}), 400
        
        # Generate unique filename
        file_id = str(uuid.uuid4())
        output_path = app.config['TEMP_FOLDER'] / f"{file_id}_converted.{target_format}"
        
        # Open and convert image
        img = Image.open(file.stream)
        
        # Convert RGBA to RGB for JPEG
        if target_format in ['jpg', 'jpeg'] and img.mode in ('RGBA', 'LA', 'P'):
            background = Image.new('RGB', img.size, (255, 255, 255))
            if img.mode == 'P':
                img = img.convert('RGBA')
            background.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
            img = background
        
        # Save in new format
        save_kwargs = {'optimize': True}
        
        # Format-specific settings
        if target_format in ['jpg', 'jpeg', 'webp']:
            save_kwargs['quality'] = 90 if target_format == 'webp' else 95
        
        # Map format names
        format_map = {
            'jpg': 'JPEG',
            'jpeg': 'JPEG',
            'png': 'PNG',
            'webp': 'WEBP',
            'bmp': 'BMP'
        }
        
        img.save(output_path, format=format_map.get(target_format, 'PNG'), **save_kwargs)
        
        return jsonify({
            'success': True,
            'file_id': file_id,
            'format': target_format,
            'download_url': url_for('download_file', file_id=file_id, file_type='converted', _external=True)
        })
    
    except Exception as e:
        logger.error(f"Prism converter error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/quantum-compress/compress', methods=['POST'])
def compress_image():
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'No image provided'}), 400
        
        file = request.files['image']
        quality = int(request.form.get('quality', 75))
        
        if not file or not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type'}), 400
        
        if quality < 1 or quality > 100:
            return jsonify({'error': 'Quality must be between 1 and 100'}), 400
        
        # Generate unique filename
        file_id = str(uuid.uuid4())
        ext = file.filename.rsplit('.', 1)[1].lower()
        output_path = app.config['TEMP_FOLDER'] / f"{file_id}_compressed.{ext}"
        
        # Open image
        img = Image.open(file.stream)
        original_size = file.content_length or 0
        
        # Compress and save
        img.save(output_path, quality=quality, optimize=True)
        
        # Get compressed size
        compressed_size = output_path.stat().st_size
        reduction = ((original_size - compressed_size) / original_size * 100) if original_size > 0 else 0
        
        return jsonify({
            'success': True,
            'file_id': file_id,
            'original_size': original_size,
            'compressed_size': compressed_size,
            'reduction_percent': round(reduction, 2),
            'download_url': url_for('download_file', file_id=file_id, file_type='compressed', _external=True)
        })
    
    except Exception as e:
        logger.error(f"Quantum compress error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/rapid-qr/generate', methods=['POST'])
def generate_qr():
    try:
        data = request.json
        text = data.get('text')
        
        if not text:
            return jsonify({'error': 'No text provided'}), 400
        
        # Generate unique filename
        file_id = str(uuid.uuid4())
        output_path = app.config['TEMP_FOLDER'] / f"{file_id}_qr.png"
        
        # Generate QR code
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=10,
            border=4,
        )
        qr.add_data(text)
        qr.make(fit=True)
        
        img = qr.make_image(fill_color="black", back_color="white")
        img.save(output_path)
        
        return jsonify({
            'success': True,
            'file_id': file_id,
            'download_url': url_for('download_file', file_id=file_id, file_type='qr', _external=True)
        })
    
    except Exception as e:
        logger.error(f"Rapid QR error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/download/<file_id>/<file_type>')
def download_file(file_id, file_type):
    try:
        # Find the file
        file_patterns = {
            'output': f"{file_id}_output.png",
            'clean': f"{file_id}_clean.*",
            'converted': f"{file_id}_converted.*",
            'compressed': f"{file_id}_compressed.*",
            'qr': f"{file_id}_qr.png"
        }
        
        pattern = file_patterns.get(file_type)
        if not pattern:
            return jsonify({'error': 'Invalid file type'}), 404
        
        # Search for file
        files = list(app.config['TEMP_FOLDER'].glob(pattern))
        if not files:
            return jsonify({'error': 'File not found'}), 404
        
        file_path = files[0]
        return send_file(file_path, as_attachment=True, download_name=file_path.name)
    
    except Exception as e:
        logger.error(f"Download error: {e}")
        return jsonify({'error': 'File not found'}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8001, debug=True)
