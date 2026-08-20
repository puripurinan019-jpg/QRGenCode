import tkinter as tk
from tkinter import messagebox
import qrcode
from PIL import Image, ImageTk

def generate_qr():
    qr_name = entry_name.get()
    url_data = entry_url.get()

    if url_data == "":
        messagebox.showwarning("คำเตือน", "กรุณากรอก URL ที่ต้องการสร้าง QR Code")
        return

    try:
        qr = qrcode.QRCode(version=1, box_size=10, border=2)
        qr.add_data(url_data)
        qr.make(fit=True)

        img = qr.make_image(fill_color="#2C3E50", back_color="white")
        
        display_img = img.resize((220, 220))
        img_tk = ImageTk.PhotoImage(display_img)
        
        qr_display_label.config(image=img_tk, text="")
        qr_display_label.image = img_tk 
        
        if qr_name:
            img.save(f"{qr_name}.png")
            messagebox.showinfo("สำเร็จ", f"บันทึกไฟล์ {qr_name}.png เรียบร้อยแล้ว")
            
    except Exception as e:
        messagebox.showerror("ข้อผิดพลาด", f"ไม่สามารถสร้าง QR Code ได้: {e}")

root = tk.Tk()
root.title("QR Code Generator")
root.geometry("400x600")

# Color Palette
BG_COLOR = "#F0F4F8" # Soft relaxing blue-grey
TEXT_COLOR = "#2C3E50" # Dark slate
BUTTON_BG = "#A8DADC" # Soft pastel teal
BUTTON_FG = "#1D3557"
ENTRY_BG = "#FFFFFF"

root.configure(bg=BG_COLOR, padx=25, pady=25)

# Header
header_label = tk.Label(root, text="QR Code Generator", font=("Segoe UI", 20, "bold"), bg=BG_COLOR, fg=TEXT_COLOR)
header_label.pack(pady=(0, 20))

# Frame for inputs
input_frame = tk.Frame(root, bg=BG_COLOR)
input_frame.pack(fill="x", pady=5)

tk.Label(input_frame, text="QR Code Name :", font=("Segoe UI", 11), bg=BG_COLOR, fg=TEXT_COLOR).pack(anchor="w")
entry_name = tk.Entry(input_frame, font=("Segoe UI", 11), bg=ENTRY_BG, fg=TEXT_COLOR, relief="flat", highlightbackground="#D3D9DF", highlightthickness=1)
entry_name.pack(fill="x", pady=(5, 15), ipady=5)

tk.Label(input_frame, text="URL / Text :", font=("Segoe UI", 11), bg=BG_COLOR, fg=TEXT_COLOR).pack(anchor="w")
entry_url = tk.Entry(input_frame, font=("Segoe UI", 11), bg=ENTRY_BG, fg=TEXT_COLOR, relief="flat", highlightbackground="#D3D9DF", highlightthickness=1)
entry_url.pack(fill="x", pady=(5, 15), ipady=5)

# Generate Button
btn_generate = tk.Button(
    root, 
    text="Generate QR Code", 
    bg=BUTTON_BG,
    fg=BUTTON_FG,
    activebackground="#457B9D",
    activeforeground="white",
    command=generate_qr,
    font=("Segoe UI", 12, "bold"),
    relief="flat",
    cursor="hand2"
)
btn_generate.pack(fill="x", pady=10, ipady=8)

# QR Code Display area
qr_frame = tk.Frame(root, bg="white", highlightbackground="#D3D9DF", highlightthickness=1)
qr_frame.pack(pady=20, padx=20)

qr_display_label = tk.Label(qr_frame, text="QR Code will appear here", bg="white", fg="#A0AAB5", font=("Segoe UI", 10), width=30, height=14)
qr_display_label.pack(padx=10, pady=10)

root.mainloop()