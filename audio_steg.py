import wave

# Use proper 16-bit end marker
END_MARKER = "1111111111111110"

def encode_audio(audio_path, data, output_path):
    song = wave.open(audio_path, 'rb')
    frames = bytearray(list(song.readframes(song.getnframes())))

    # Ensure data is bytes
    if isinstance(data, str):
        data = data.encode()

    binary_data = ''.join(format(b, '08b') for b in data)
    binary_data += END_MARKER

    # Check capacity (bits <= frames)
    if len(binary_data) > len(frames):
        raise ValueError("Data too large for this audio!")

    for i in range(len(binary_data)):
        frames[i] = (frames[i] & 254) | int(binary_data[i])

    modified = wave.open(output_path, 'wb')
    modified.setparams(song.getparams())
    modified.writeframes(bytes(frames))
    modified.close()
    song.close()


def decode_audio(audio_path):
    song = wave.open(audio_path, 'rb')
    frames = bytearray(list(song.readframes(song.getnframes())))
    song.close()

    binary_data = ""

    # Extract LSBs
    for i in range(len(frames)):
        binary_data += str(frames[i] & 1)

    # Find END_MARKER
    end_index = binary_data.find(END_MARKER)

    if end_index == -1:
        raise ValueError("No hidden data found!")

    binary_data = binary_data[:end_index]

    data = []
    for i in range(0, len(binary_data), 8):
        byte = binary_data[i:i+8]
        if len(byte) < 8:
            break
        data.append(int(byte, 2))

    return bytes(data)