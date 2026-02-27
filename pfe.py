import customtkinter as ctk
from tkinter import colorchooser, filedialog
from PIL import Image, ImageTk, ImageDraw, ImageFilter
from google import genai
import google.generativeai as genai

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class PaintAI:
    def __init__(self, root):
        self.root = root
        # ctk.set_appearance_mode("light")
        # ctk.set_default_color_theme("blue")
        self.root.geometry("1200x1300")
        self.root.title("AI Paint App")

        self.current_color = "#000000"
        self.brush_size = 5

        # ================== حجم اللوحة الكبير ==================
        self.canvas_width = 1400
        self.canvas_height = 600
        self.image = Image.new("RGB", (self.canvas_width, self.canvas_height), "white")
        self.draw = ImageDraw.Draw(self.image)

        # ================== الشاشة الرئيسية ==================
        self.screen = ctk.CTkFrame(root)
        self.screen.pack(fill="both", expand=True)

        # لوحة الأزرار على اليسار
        left = ctk.CTkFrame(self.screen, width=200)
        left.pack(side="left", fill="y", padx=10, pady=10)

        ctk.CTkButton(left, text="Alcohol-based color", command=self.choose_color, fg_color="#ffffff", text_color="#000000").pack(pady=10)
        ctk.CTkButton(left, text="erase all", command=self.clear_canvas, fg_color="#ffffff", text_color="#000000").pack(pady=10)
        ctk.CTkButton(left, text="eraser", command=self.use_eraser, fg_color="#ffffff", text_color="#000000").pack(pady=10)
        ctk.CTkButton(left, text="Save the image", command=self.save_image, fg_color="#ffffff", text_color="#000000").pack(pady=10)
        ctk.CTkButton(left, text="ُEnter the image", command=self.load_image, fg_color="#ffffff", text_color="#000000").pack(pady=10)

        # شريط تغيير حجم الفرشاة
        ctk.CTkLabel(left, text="Size:").pack(pady=(20, 5))
        self.brush_slider = ctk.CTkSlider(left, from_=1, to=100, number_of_steps=99, command=self.change_brush)
        self.brush_slider.set(self.brush_size)
        self.brush_slider.pack(pady=5)
        self.brush_label = ctk.CTkLabel(left, text=f"{self.brush_size}")
        self.brush_label.pack(pady=(0, 20))

        # زر الذكاء الاصطناعي      convert_to_real
        ctk.CTkButton(left, text="🧠 AI Transformation", command=self.convert_to_real, fg_color="#ffffff", text_color="#000000").pack(pady=10)

        # ================== لوحة الرسم على اليمين ==================
        right = ctk.CTkFrame(self.screen)
        right.pack(side="left", fill="both", expand=True, padx=10, pady=10)

        self.canvas = ctk.CTkCanvas(right, width=self.canvas_width, height=self.canvas_height, bg="white")
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<B1-Motion>", self.paint)

        # ================== شاشة AI (معاينة التحويل) ==================
        self.screen_ai = ctk.CTkFrame(root)
        top_ai = ctk.CTkFrame(self.screen_ai)
        top_ai.pack(fill="x")
        ctk.CTkButton(top_ai, text="⬅️ Back", command=self.show_main_screen).pack(side="left", padx=10, pady=5)

        self.ai_label = ctk.CTkLabel(self.screen_ai, text="Transform Drawing into Reality", font=("Arial", 20))
        self.ai_label.pack(pady=20)
        self.ai_image_label = ctk.CTkLabel(self.screen_ai, text=None)
        self.ai_image_label.pack(pady=20)

    # ================== وظائف ==================
    def show_main_screen(self):
        self.screen_ai.pack_forget()
        self.screen.pack(fill="both", expand=True)

    def choose_color(self):
        color = colorchooser.askcolor()[1]
        if color:
            self.current_color = color

    def paint(self, event):
        x1 = event.x - self.brush_size
        y1 = event.y - self.brush_size
        x2 = event.x + self.brush_size
        y2 = event.y + self.brush_size
        self.canvas.create_oval(x1, y1, x2, y2, fill=self.current_color, outline=self.current_color)
        self.draw.ellipse([x1, y1, x2, y2], fill=self.current_color, outline=self.current_color)

    def clear_canvas(self):
        self.canvas.delete("all")
        self.draw.rectangle([0, 0, self.canvas_width, self.canvas_height], fill="white")

    def save_image(self):
        path = filedialog.asksaveasfilename(defaultextension=".png")
        if path:
            self.image.save(path)

    def load_image(self):
        path = filedialog.askopenfilename(filetypes=[("Images", "*.png;*.jpg;*.jpeg")])
        if path:
            self.canvas.delete("all")
            img = Image.open(path)
            img = img.resize((self.canvas_width, self.canvas_height))
            self.tk_img = ImageTk.PhotoImage(img)
            self.canvas.create_image(0, 0, anchor="nw", image=self.tk_img)
            self.image.paste(img, (0, 0))

    def use_eraser(self):
        self.current_color = "white"
        self.brush_size = 40
        self.brush_slider.set(self.brush_size)
        self.brush_label.configure(text=f"{self.brush_size}")

    def change_brush(self, value):
        # api_key = 'AIzaSyDwc39-sqycPTMP_6uVP6Bt0Psm90RrIlo'
        self.brush_size = int(value)
        self.brush_label.configure(text=f"{self.brush_size}")
    def convert_to_real():
        # api_key = 'AIzaSyDwc39-sqycPTMP_6uVP6Bt0Psm90RrIlo'
        realistic = self.image.filter(ImageFilter.DETAIL).filter(ImageFilter.SHARPEN)
        self.result_img = ImageTk.PhotoImage(realistic)  


    # ================== تحويل AI ==================

        # عمل نسخة واقعية من الرسم
        # realistic = self.image.filter(ImageFilter.DETAIL).filter(ImageFilter.SHARPEN)
        # self.result_img = ImageTk.PhotoImage(realistic)  

        # عرض شاشة AI مع النتيجة
        # api_key = 'AIzaSyDwc39-sqycPTMP_6uVP6Bt0Psm90RrIlo'
        self.screen.pack_forget()
        self.screen_ai.pack(fill="both", expand=True)
        self.ai_image_label.configure(image=self.result_img)
        self.ai_label.configure(text="✅ Transformation Completed Successfully", api_key='AIzaSyDwc39-sqycPTMP_6uVP6Bt0Psm90RrIlo')
        self.ai_image_label.update() 


root = ctk.CTk()
app = PaintAI(root)
root.mainloop()