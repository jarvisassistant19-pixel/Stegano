import requests
import json
from PIL import Image
import io

print("=" * 60)
print("AEON Functionality Test")
print("=" * 60)

BASE_URL = "http://localhost:8001"

# Test 1: Rapid QR Generation
print("\n1. Testing Rapid QR Generation...")
try:
    response = requests.post(
        f"{BASE_URL}/api/rapid-qr/generate",
        json={"text": "https://aeon-privacy.com"},
        headers={"Content-Type": "application/json"}
    )
    if response.status_code == 200:
        data = response.json()
        print(f"   ✓ QR Code generated successfully")
        print(f"   ✓ File ID: {data['file_id']}")
    else:
        print(f"   ✗ Failed: {response.status_code}")
except Exception as e:
    print(f"   ✗ Error: {e}")

# Test 2: Image Compression
print("\n2. Testing Quantum Compress...")
try:
    # Create a test image
    img = Image.new('RGB', (800, 600), color='red')
    img_bytes = io.BytesIO()
    img.save(img_bytes, format='PNG')
    img_bytes.seek(0)
    
    files = {'image': ('test.png', img_bytes, 'image/png')}
    data = {'quality': '75'}
    
    response = requests.post(
        f"{BASE_URL}/api/quantum-compress/compress",
        files=files,
        data=data
    )
    
    if response.status_code == 200:
        result = response.json()
        print(f"   ✓ Image compressed successfully")
        print(f"   ✓ Original: {result['original_size']} bytes")
        print(f"   ✓ Compressed: {result['compressed_size']} bytes")
        print(f"   ✓ Reduction: {result['reduction_percent']}%")
    else:
        print(f"   ✗ Failed: {response.status_code}")
except Exception as e:
    print(f"   ✗ Error: {e}")

# Test 3: Format Conversion
print("\n3. Testing Prism Converter...")
try:
    img = Image.new('RGB', (400, 300), color='blue')
    img_bytes = io.BytesIO()
    img.save(img_bytes, format='PNG')
    img_bytes.seek(0)
    
    files = {'image': ('test.png', img_bytes, 'image/png')}
    data = {'format': 'jpg'}
    
    response = requests.post(
        f"{BASE_URL}/api/prism-converter/convert",
        files=files,
        data=data
    )
    
    if response.status_code == 200:
        result = response.json()
        print(f"   ✓ Format converted successfully")
        print(f"   ✓ New format: {result['format'].upper()}")
    else:
        print(f"   ✗ Failed: {response.status_code}")
except Exception as e:
    print(f"   ✗ Error: {e}")

# Test 4: Metadata Wiper
print("\n4. Testing Metadata Wiper...")
try:
    img = Image.new('RGB', (400, 300), color='green')
    img_bytes = io.BytesIO()
    img.save(img_bytes, format='JPEG')
    img_bytes.seek(0)
    
    files = {'image': ('test.jpg', img_bytes, 'image/jpeg')}
    
    response = requests.post(
        f"{BASE_URL}/api/metadata-wiper/clean",
        files=files
    )
    
    if response.status_code == 200:
        result = response.json()
        print(f"   ✓ Metadata removed successfully")
        print(f"   ✓ {result['message']}")
    else:
        print(f"   ✗ Failed: {response.status_code}")
except Exception as e:
    print(f"   ✗ Error: {e}")

# Test 5: Steganography (Encode)
print("\n5. Testing Aeon Stealth (Encode)...")
try:
    img = Image.new('RGB', (800, 600), color='purple')
    img_bytes = io.BytesIO()
    img.save(img_bytes, format='PNG')
    img_bytes.seek(0)
    
    files = {'image': ('test.png', img_bytes, 'image/png')}
    # Simulate client-side encrypted message
    data = {'encrypted_message': 'U2FsdGVkX1+encrypted_test_message'}
    
    response = requests.post(
        f"{BASE_URL}/api/stealth/encode",
        files=files,
        data=data
    )
    
    if response.status_code == 200:
        result = response.json()
        print(f"   ✓ Message hidden successfully")
        print(f"   ✓ File ID: {result['file_id']}")
    else:
        print(f"   ✗ Failed: {response.status_code}")
except Exception as e:
    print(f"   ✗ Error: {e}")

print("\n" + "=" * 60)
print("All functionality tests completed!")
print("=" * 60)
