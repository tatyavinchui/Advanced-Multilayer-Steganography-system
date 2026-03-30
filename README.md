# Advanced Multi-Layer Steganography System

This project is a Python-based steganography system that allows users to hide secret data inside images and audio files securely using encryption and multi-layer techniques.

--------------------------------------------------

FEATURES

- Secure encryption using Fernet (AES-based)
- Hide text inside images (PNG)
- Hide text inside audio files (WAV)
- Double layer steganography (image inside image)
- Steganalysis to detect hidden data
- Simple GUI using Tkinter

--------------------------------------------------

PROJECT FILES

main.py             -> Main GUI application
image_steg.py       -> Image steganography logic
audio_steg.py       -> Audio steganography logic
crypto_utils.py     -> Encryption and hashing
steganalysis.py     -> Detection system
requirements.txt    -> Required libraries
output/             -> Saved output files

--------------------------------------------------

INSTALLATION

1. Clone the repository:
git clone https://github.com/your-username/steganography-project.git

2. Open the folder:
cd steganography-project

3. Install dependencies:
pip install -r requirements.txt

--------------------------------------------------

RUN PROJECT

python main.py

--------------------------------------------------

HOW IT WORKS

1. Encryption
- Message is encrypted using Fernet
- SHA-256 hash is added for integrity

2. Image Steganography
- Uses LSB (Least Significant Bit)
- Stores data inside pixel values

3. Audio Steganography
- Uses LSB of audio frames
- Works with WAV files

4. Double Layer Security
- First hide text inside an image
- Then hide that image inside another image

5. Steganalysis
- Detects hidden data using:
  - Pixel correlation
  - LSB distribution

--------------------------------------------------

FUNCTIONS

- Hide text in image
- Extract text from image
- Double layer hide/extract
- Hide text in audio
- Extract text from audio
- Detect steganography

--------------------------------------------------

TECHNOLOGIES USED

- Python
- Tkinter
- NumPy
- Pillow (PIL)
- Cryptography (Fernet)

--------------------------------------------------

LIMITATIONS

- Only PNG images supported
- Only WAV audio supported
- Limited data capacity based on file size

--------------------------------------------------

APPLICATIONS

- Secure communication
- Cybersecurity
- Data hiding
- Digital watermarking

--------------------------------------------------

FUTURE IMPROVEMENTS

- Support JPG and MP3
- Add video steganography
- Improve detection using AI

--------------------------------------------------

AUTHOR

Aashish Parihar

--------------------------------------------------

If you like this project, give it a star on GitHub!
