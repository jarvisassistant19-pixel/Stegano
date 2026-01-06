# AEON - Privacy-First Digital Utility Suite

A production-grade, privacy-focused digital utility suite built with Flask and Vanilla HTML/CSS/JS. AEON provides timeless tools for the digital age with zero-knowledge architecture.

## 🚀 Features

### 1. **Aeon Stealth** - Secure Steganography
- Hide encrypted messages inside images
- Zero-knowledge architecture with client-side AES-256 encryption
- Messages are encrypted before upload and decrypted after download
- Supports PNG, JPG, WebP, BMP formats

### 2. **Metadata Wiper** - Privacy Protection
- Remove all EXIF data from images
- Strip GPS coordinates, camera info, and device metadata
- Perfect for privacy-conscious sharing
- Maintains image quality while removing metadata

### 3. **Prism Converter** - Smart Format Conversion
- Convert between PNG, JPG, WebP, and BMP
- Intelligent format optimization
- Handles transparency and color space conversion
- High-quality output

### 4. **Quantum Compress** - Intelligent Compression
- Quality-controlled image compression
- Real-time size reduction feedback
- Maintains visual fidelity
- Adjustable compression levels (1-100%)

### 5. **Rapid QR** - QR Code Generator
- Generate high-quality QR codes instantly
- High error correction enabled
- Supports URLs, text, contact info, and more
- PNG output format

## 🏗️ Architecture

### Backend (Flask)
- **Framework**: Flask 3.1.2
- **Image Processing**: Pillow 11.3.0
- **Steganography**: Stegano 2.0.0
- **QR Generation**: qrcode 8.2
- **EXIF Handling**: piexif 1.1.3

### Frontend (Vanilla JS)
- **No frameworks** - Pure HTML/CSS/JavaScript
- **Styling**: Custom CSS with CSS Variables
- **Typography**: Inter & Space Grotesk fonts
- **Encryption**: CryptoJS 4.2.0 (client-side AES-256)

### Security Features
- Zero-knowledge architecture (client-side encryption)
- UUID-based file naming for security
- Auto-cleanup (files deleted after 5 minutes)
- No data persistence
- 16MB max file size limit

## 📁 Project Structure

```
/app/backend/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── static/
│   ├── style.css         # Main stylesheet with theme support
│   └── script.js         # Client-side JavaScript
├── templates/
│   ├── base.html         # Base template
│   ├── index.html        # Home page
│   ├── stealth.html      # Steganography tool
│   ├── metadata_wiper.html
│   ├── prism_converter.html
│   ├── quantum_compress.html
│   └── rapid_qr.html
├── uploads/              # Temporary upload directory
└── temp/                 # Temporary processing directory
```

## 🚀 Getting Started

### Installation

1. Install dependencies:
```bash
cd /app/backend
pip install -r requirements.txt
```

2. Start the Flask server:
```bash
python app.py
```

The application will be available at `http://localhost:8001`

### Development

- **Hot Reload**: Flask debug mode is enabled
- **Auto-cleanup**: Background thread removes files older than 5 minutes
- **Logging**: All operations are logged to console

## 🎨 Design Features

### Theme Support
- Dark mode (default)
- Light mode
- Persistent theme selection (localStorage)
- Smooth transitions between themes

### UI/UX
- High-end SaaS aesthetic (Linear/Vercel inspired)
- Glassmorphism effects
- Fluid micro-interactions
- Responsive design
- Drag-and-drop file uploads
- Real-time feedback

### Typography
- **Headlines**: Space Grotesk (500-700)
- **Body**: Inter (300-800)
- Professional, modern appearance

## 🔒 Privacy & Security

### Zero-Knowledge Architecture
All sensitive data (secret messages in Aeon Stealth) is encrypted client-side before upload:
1. User enters message
2. CryptoJS encrypts with AES-256 on client
3. Encrypted data is sent to server
4. Server embeds encrypted data (never sees plaintext)
5. User downloads image with encrypted message
6. User uploads image to decrypt
7. Server extracts encrypted data
8. Client decrypts locally

### File Management
- UUID-based file naming (prevents enumeration)
- Automatic cleanup after 5 minutes
- No long-term storage
- No user data persistence

### Security Headers
- File size limits (16MB)
- File type validation
- Secure file handling
- Error handling without information leakage

## 📊 API Endpoints

### Stealth Steganography
- `POST /api/stealth/encode` - Hide encrypted message in image
- `POST /api/stealth/decode` - Extract encrypted message from image

### Metadata Wiper
- `POST /api/metadata-wiper/clean` - Remove all metadata from image

### Prism Converter
- `POST /api/prism-converter/convert` - Convert image format

### Quantum Compress
- `POST /api/quantum-compress/compress` - Compress image with quality control

### Rapid QR
- `POST /api/rapid-qr/generate` - Generate QR code from text

### Downloads
- `GET /download/<file_id>/<file_type>` - Download processed file

## 🛠️ Technology Stack

### Backend
- **Python 3.11+**
- **Flask 3.1.2** - Web framework
- **Pillow 11.3.0** - Image processing
- **Stegano 2.0.0** - LSB steganography
- **qrcode 8.2** - QR code generation
- **piexif 1.1.3** - EXIF metadata handling

### Frontend
- **Vanilla JavaScript** - No frameworks
- **CSS Variables** - Theme management
- **CryptoJS 4.2.0** - Client-side encryption
- **Google Fonts** - Inter & Space Grotesk

## 🌐 Browser Support

- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

## 📝 License

This project is built for privacy-focused users. All files are automatically deleted after 5 minutes. No data is stored or logged.

## 🎯 Future Enhancements

Potential features to add:
- Batch processing
- More image formats (TIFF, HEIC)
- Video format support
- PDF tools
- Advanced encryption options
- Custom QR code styling
- Image filters and effects
- Watermark tools

## 💡 Usage Tips

### Aeon Stealth
- Use PNG format for best steganography results
- Keep messages under 10KB for reliability
- Same encryption key is used for all operations

### Metadata Wiper
- Always use this before sharing photos online
- Prevents location tracking
- Removes camera and device information

### Prism Converter
- WebP offers best compression with quality
- PNG for images requiring transparency
- JPG for photographs (smaller file sizes)

### Quantum Compress
- Quality 85-95 for photos
- Quality 60-75 for web images
- Lower quality for smaller file sizes

### Rapid QR
- Keep data concise for better scannability
- High error correction allows 30% damage tolerance
- Works with any QR code reader

## 🤝 Contributing

Built with production-grade code quality:
- Comprehensive error handling
- Input validation
- Secure file operations
- Clean, modular code
- Detailed logging

---

**AEON** - *Privacy-first, always.*
