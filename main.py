import tkinter as tk
from tkinter import filedialog, messagebox
import os

from crypto_utils import encrypt_data, decrypt_data
from image_steg import encode_image, decode_image, hide_image_inside_image, extract_image_from_image
from audio_steg import encode_audio, decode_audio
from steganalysis import detect_stego

os.makedirs("output", exist_ok=True)

# ================= FUNCTIONS =================

def hide_text_image(message, password):
    message = message.strip()
    password = password.strip()

    if not message or not password:
        messagebox.showerror("Error", "Message and Password required!")
        return

    cover = filedialog.askopenfilename(
        title="Select Cover Image",
        filetypes=[("PNG files", "*.png")]
    )

    if not cover:
        return

    try:
        encrypted = encrypt_data(message.encode(), password)
        encode_image(cover, encrypted, "output/stego.png")
        messagebox.showinfo("Success", "Saved as output/stego.png")
    except Exception as e:
        messagebox.showerror("Error", str(e))


def extract_text_image(password):
    password = password.strip()

    if not password:
        messagebox.showerror("Error", "Password required!")
        return

    stego = filedialog.askopenfilename(
        title="Select Stego Image",
        filetypes=[("PNG files", "*.png")]
    )

    if not stego:
        return

    try:
        encrypted = decode_image(stego)
        decrypted = decrypt_data(encrypted, password)
        message = decrypted.decode()

        with open("output/extracted_message.txt", "w", encoding="utf-8") as f:
            f.write(message)

        messagebox.showinfo("Extracted",
                            f"{message}\n\nSaved as output/extracted_message.txt")

    except Exception:
        messagebox.showerror("Error", "Wrong Password or Corrupted Image!")



# ================= DOUBLE LAYER =================

def hide_double_layer(message, password):
    message = message.strip()
    password = password.strip()

    if not message or not password:
        messagebox.showerror("Error", "Message and Password required!")
        return

    outer = filedialog.askopenfilename(
        title="Select Outer Image",
        filetypes=[("PNG files", "*.png")]
    )

    if not outer:
        return

    inner = filedialog.askopenfilename(
        title="Select Inner Image",
        filetypes=[("PNG files", "*.png")]
    )

    if not inner:
        return

    try:
        # Step 1: Encrypt text
        encrypted_text = encrypt_data(message.encode(), password)

        # Step 2: Hide encrypted text inside INNER image
        temp_inner = "output/temp_inner.png"
        encode_image(inner, encrypted_text, temp_inner)

        # Step 3: Hide temp_inner inside OUTER image
        hide_image_inside_image(outer, temp_inner, "output/double_stego.png")

        messagebox.showinfo("Success",
                            "Double Layer Created!\nSaved as output/double_stego.png")

    except Exception as e:
        messagebox.showerror("Error", str(e))


def extract_double_layer(password):
    password = password.strip()

    if not password:
        messagebox.showerror("Error", "Password required!")
        return

    stego = filedialog.askopenfilename(
        title="Select Double Stego Image",
        filetypes=[("PNG files", "*.png")]
    )

    if not stego:
        return

    try:
        # Step 1: Extract inner image from outer
        extracted_inner = "output/extracted_inner.png"
        extract_image_from_image(stego, extracted_inner)

        # Step 2: Extract encrypted text from extracted inner
        encrypted = decode_image(extracted_inner)

        if not encrypted:
            raise ValueError("No hidden data found!")

        decrypted = decrypt_data(encrypted, password)
        message = decrypted.decode()

        with open("output/double_extracted_message.txt", "w", encoding="utf-8") as f:
            f.write(message)

        messagebox.showinfo(
            "Extracted",
            f"{message}\n\nSaved as output/double_extracted_message.txt"
        )

    except Exception:
        messagebox.showerror("Error", "Wrong Password or Corrupted Double Image!")


# ================= AUDIO HIDE =================

def hide_audio(message, password):
    message = message.strip()
    password = password.strip()

    if not message or not password:
        messagebox.showerror("Error", "Message and Password required!")
        return

    audio = filedialog.askopenfilename(
        title="Select WAV File",
        filetypes=[("WAV files", "*.wav")]
    )

    if not audio:
        return

    try:
        encrypted = encrypt_data(message.encode(), password)
        encode_audio(audio, encrypted, "output/stego_audio.wav")
        messagebox.showinfo("Success", "Saved as output/stego_audio.wav")
    except Exception as e:
        messagebox.showerror("Error", str(e))

## ================= AUDIO EXTRACT =================

def extract_audio(password):
    password = password.strip()

    if not password:
        messagebox.showerror("Error", "Password required!")
        return

    audio = filedialog.askopenfilename(
        title="Select Stego WAV File",
        filetypes=[("WAV files", "*.wav")]
    )

    if not audio:
        return

    try:
        hidden_data = decode_audio(audio)
        decrypted = decrypt_data(hidden_data, password)
        messagebox.showinfo("Extracted Message", decrypted.decode())
    except Exception as e:
        messagebox.showerror("Error", str(e))

# ================= STEGANALYSIS =================

def analyze_image():
    image = filedialog.askopenfilename(
        title="Select Image",
        filetypes=[("PNG files", "*.png")]
    )

    if not image:
        return

    try:
        result = detect_stego(image)
        messagebox.showinfo("Steganalysis Result", result)
    except Exception as e:
        messagebox.showerror("Error", str(e))


# ================= UI =================

root = tk.Tk()
root.title("Advanced Multi-Layer Steganography System")
root.geometry("950x900")
root.configure(bg="#000000")

TITLE_FONT = ("Consolas", 20, "bold")
LABEL_FONT = ("Consolas", 11)
ENTRY_BG = "#0d0d0d"
ENTRY_FG = "#00ff00"
BTN_BG = "#003300"
BTN_FG = "#00ff00"
FRAME_BG = "#000000"

# ================= SCROLLABLE SETUP =================
canvas = tk.Canvas(root, bg="#000000", highlightthickness=0)
scrollbar = tk.Scrollbar(root, orient="vertical", command=canvas.yview)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

canvas.configure(yscrollcommand=scrollbar.set)

scrollable_frame = tk.Frame(canvas, bg="#000000")

window = canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")

def resize_canvas(event):
    canvas.itemconfig(window, width=event.width)

canvas.bind("<Configure>", resize_canvas)

scrollable_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
)

# Mouse Wheel Scroll
canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(int(-1*(e.delta/120)), "units"))

# ================= TITLE =================
tk.Label(scrollable_frame,
         text="💀 ADVANCED MULTI-LAYER STEGANOGRAPHY SYSTEM 💀",
         font=TITLE_FONT,
         bg="#000000",
         fg="#00ff00").pack(pady=20)

# ================= HIDE TEXT =================
frame1 = tk.LabelFrame(scrollable_frame, text=">> Hide Text in Image",
                       bg=FRAME_BG, fg="#00ff00", font=LABEL_FONT)
frame1.pack(fill="x", padx=20, pady=10)

hide_msg = tk.Entry(frame1, width=90, bg=ENTRY_BG, fg=ENTRY_FG,
                    insertbackground="#00ff00")
hide_msg.pack(pady=5)

hide_pass = tk.Entry(frame1, width=90, show="*", bg=ENTRY_BG,
                     fg=ENTRY_FG, insertbackground="#00ff00")
hide_pass.pack(pady=5)

tk.Button(frame1, text="Encrypt & Hide",
          bg=BTN_BG, fg=BTN_FG,
          activebackground="#00ff00",
          command=lambda: hide_text_image(hide_msg.get(), hide_pass.get())
          ).pack(pady=8)

# ================= EXTRACT TEXT =================
frame2 = tk.LabelFrame(scrollable_frame, text=">> Extract Text from Image",
                       bg=FRAME_BG, fg="#00ff00", font=LABEL_FONT)
frame2.pack(fill="x", padx=20, pady=10)

extract_pass = tk.Entry(frame2, width=90, show="*", bg=ENTRY_BG,
                        fg=ENTRY_FG, insertbackground="#00ff00")
extract_pass.pack(pady=5)

tk.Button(frame2, text="Decrypt & Extract",
          bg=BTN_BG, fg=BTN_FG,
          activebackground="#00ff00",
          command=lambda: extract_text_image(extract_pass.get())
          ).pack(pady=8)

# ================= DOUBLE LAYER CREATE =================
frame3 = tk.LabelFrame(scrollable_frame, text=">> Double Layer - Create",
                       bg=FRAME_BG, fg="#00ff00", font=LABEL_FONT)
frame3.pack(fill="x", padx=20, pady=10)

double_msg = tk.Entry(frame3, width=90, bg=ENTRY_BG,
                      fg=ENTRY_FG, insertbackground="#00ff00")
double_msg.pack(pady=5)

double_create_pass = tk.Entry(frame3, width=90, show="*",
                              bg=ENTRY_BG, fg=ENTRY_FG,
                              insertbackground="#00ff00")
double_create_pass.pack(pady=5)

tk.Button(frame3, text="Create Double Layer",
          bg=BTN_BG, fg=BTN_FG,
          activebackground="#00ff00",
          command=lambda: hide_double_layer(double_msg.get(), double_create_pass.get())
          ).pack(pady=8)

# ================= DOUBLE LAYER EXTRACT =================
frame3b = tk.LabelFrame(scrollable_frame, text=">> Double Layer - Extract",
                        bg=FRAME_BG, fg="#00ff00", font=LABEL_FONT)
frame3b.pack(fill="x", padx=20, pady=10)

double_extract_pass = tk.Entry(frame3b, width=90, show="*",
                               bg=ENTRY_BG, fg=ENTRY_FG,
                               insertbackground="#00ff00")
double_extract_pass.pack(pady=5)

tk.Button(frame3b, text="Extract Double Layer",
          bg=BTN_BG, fg=BTN_FG,
          activebackground="#00ff00",
          command=lambda: extract_double_layer(double_extract_pass.get())
          ).pack(pady=8)

# ================= AUDIO - HIDE =================
frame4 = tk.LabelFrame(scrollable_frame, text=">> Hide Text in Audio",
                       bg=FRAME_BG, fg="#00ff00", font=LABEL_FONT)
frame4.pack(fill="x", padx=20, pady=10)

audio_msg = tk.Entry(frame4, width=90, bg=ENTRY_BG,
                     fg=ENTRY_FG, insertbackground="#00ff00")
audio_msg.pack(pady=5)

audio_pass = tk.Entry(frame4, width=90, show="*",
                      bg=ENTRY_BG, fg=ENTRY_FG,
                      insertbackground="#00ff00")
audio_pass.pack(pady=5)

tk.Button(frame4, text="Encrypt & Hide in Audio",
          bg=BTN_BG, fg=BTN_FG,
          activebackground="#00ff00",
          command=lambda: hide_audio(audio_msg.get(), audio_pass.get())
          ).pack(pady=8)

# ================= AUDIO - EXTRACT =================
frame4b = tk.LabelFrame(scrollable_frame, text=">> Extract Text from Audio",
                        bg=FRAME_BG, fg="#00ff00", font=LABEL_FONT)
frame4b.pack(fill="x", padx=20, pady=10)

audio_extract_pass = tk.Entry(frame4b, width=90, show="*",
                              bg=ENTRY_BG, fg=ENTRY_FG,
                              insertbackground="#00ff00")
audio_extract_pass.pack(pady=5)

tk.Button(frame4b, text="Decrypt & Extract from Audio",
          bg=BTN_BG, fg=BTN_FG,
          activebackground="#00ff00",
          command=lambda: extract_audio(audio_extract_pass.get())
          ).pack(pady=8)

# ================= STEGANALYSIS =================
frame5 = tk.LabelFrame(scrollable_frame, text=">> Steganalysis Detection",
                       bg=FRAME_BG, fg="#00ff00", font=LABEL_FONT)
frame5.pack(fill="x", padx=20, pady=10)

tk.Button(frame5, text="Analyze Image",
          bg=BTN_BG, fg=BTN_FG,
          activebackground="#00ff00",
          command=analyze_image).pack(pady=8)

root.mainloop()