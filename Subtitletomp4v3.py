import sys
import time
import textwrap
import webbrowser
import re
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, colorchooser
import threading
import os
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageTk

HAS_BIDI = False
try:
    import arabic_reshaper
    from bidi.algorithm import get_display
    HAS_BIDI = True
except ImportError:
    HAS_BIDI = False

CONFIG_IDIOMAS = {
    "KOREAN": {
        "fuente_archivo": "malgun.ttf", 
        "nombre_comun": "Malgun Gothic", 
        "size": 32, "size_mp4": 65, "width_px": 1400, 
        "idiomas": ["Korean"]
    },
    "CJK": {
        "fuente_archivo": "msyh.ttc", 
        "nombre_comun": "Microsoft YaHei", 
        "size": 32, "size_mp4": 60, "width_px": 1400, 
        "idiomas": ["Chinese", "Japanese"]
    },
    "ARABIC_PERSIAN_URDU": {
        "fuente_archivo": "segoeui.ttf", 
        "nombre_comun": "Segoe UI", 
        "size": 32, "size_mp4": 60, "width_px": 1400, 
        "idiomas": ["Arabic", "Persian", "Urdu", "Pashto", "Kurdish", "Punjabi-Pakistan"],
        "rtl": True,
        "shaping": True
    },
    "HEBREW": {
        "fuente_archivo": "segoeui.ttf", 
        "nombre_comun": "Segoe UI", 
        "size": 32, "size_mp4": 60, "width_px": 1400, 
        "idiomas": ["Hebrew"],
        "rtl": True,
        "shaping": False
    },
    "LEELAWADEE_SCRIPTS": {
        "fuente_archivo": [
            "LeelawUI.ttf", 
            "LeelaUIb.ttf", 
            "leelawad.ttf", 
            "LEELAWAD.TTF",
            "laoui.ttf"
        ], 
        "nombre_comun": "Leelawadee UI", 
        "size": 30, "size_mp4": 75, "width_px": 1400, 
        "idiomas": ["Thai", "Lao"]
    },
    "BURMESE": {
        "fuente_archivo": "mmrtext.ttf", 
        "nombre_comun": "Myanmar Text", 
        "size": 30, "size_mp4": 70, "width_px": 1400, 
        "idiomas": ["Burmese"]
    },
    "INDIC_SCRIPTS": {
        "fuente_archivo": ["nirmala.ttc", "Nirmala.ttf", "nirmalab.ttf", "NirmalaB.ttf"], 
        "nombre_comun": "Nirmala UI", 
        "size": 30, "size_mp4": 80, "width_px": 1400, 
        "idiomas": [
            "Bengali", "Punjabi-India", "Telugu", "Tamil", 
            "Nepali", "Hindi", "Marathi", "Sinhala", "Gujarati", "Malayalam"
        ]
    },
    "GEORGIAN": {
        "fuente_archivo": "sylfaen.ttf", 
        "nombre_comun": "Sylfaen", 
        "size": 30, "size_mp4": 70, "width_px": 1400, 
        "idiomas": ["Georgian"]
    },
    "ETHIOPIC": {
        "fuente_archivo": "ebrima.ttf", 
        "nombre_comun": "Ebrima", 
        "size": 30, "size_mp4": 75, "width_px": 1400, 
        "idiomas": ["Amharic"]
    },
    "ARMENIAN": {
        "fuente_archivo": "segoeui.ttf", 
        "nombre_comun": "Segoe UI", 
        "size": 30, "size_mp4": 60, "width_px": 1400, 
        "idiomas": ["Armenian"]
    },
    "CYRILLIC": {
        "fuente_archivo": "segoeui.ttf", 
        "nombre_comun": "Segoe UI", 
        "size": 28, "size_mp4": 60, "width_px": 1400, 
        "idiomas": ["Russian", "Ukrainian", "Belarusian", "Bulgarian", "Serbian", "Macedonian", "Kazakh", "Mongolian"]
    },
    "LATIN_STANDARD": {
        "fuente_archivo": "segoeui.ttf", 
        "nombre_comun": "Segoe UI", 
        "size": 28, "size_mp4": 60, "width_px": 1400, 
        "idiomas": [
            "Spanish", "English", "Italian", "French", "Portuguese", "German", "Polish", "Dutch",
            "Turkish", "Indonesian", "Filipino", "Vietnamese", "Swahili", "Romanian", "Malay", "Hausa",
            "Greek", "Yoruba", "Sundanese", "Zulu", "Afrikaans", "Hungarian", "Czech", "Swedish",
            "Albanian", "Croatian", "Danish", "Finnish", "Slovak", "Norwegian", "Lombard", "Bosnian",
            "Lithuanian", "Pangasinan", "Slovenian", "Galician", "Irish", "Estonian", "Latin", "Catalan",
            "Quechua", "Azerbaijani"
        ]
    }
}

LISTA_IDIOMAS = sorted([
    "Spanish", "English", "Italian", "French", "Portuguese", "German", "Polish", "Ukrainian",
    "Russian", "Dutch", "Chinese", "Japanese", "Korean", "Arabic", "Turkish", "Persian",
    "Indonesian", "Bengali", "Urdu", "Filipino", "Vietnamese", "Hindi", "Swahili", "Romanian",
    "Punjabi-Pakistan", "Punjabi-India", "Telugu", "Malay", "Tamil", "Hausa", "Thai",
    "Greek", "Yoruba", "Pashto", "Sundanese", "Kurdish", "Burmese", "Amharic", "Nepali",
    "Zulu", "Afrikaans", "Hungarian", "Serbian", "Czech", "Swedish", "Hebrew", "Bulgarian",
    "Albanian", "Belarusian", "Armenian", "Croatian", "Danish", "Mongolian", "Finnish", "Slovak",
    "Norwegian", "Lombard", "Bosnian", "Lithuanian", "Pangasinan", "Macedonian", "Slovenian",
    "Galician", "Irish", "Estonian", "Latin", "Catalan", "Marathi", "Sinhala", "Gujarati",
    "Quechua", "Georgian", "Azerbaijani", "Lao", "Kazakh", "Malayalam"
])

FPS = 30
SIGNOS_PUNTO = ['.', '?', '!', ':', '。', '？', '！', '।', '؟']
SIGNOS_COMA = [',', ';', '，', '；', '،', '、']

FORMATOS_VIDEO = {
    "16:9 Horizontal (1920x1080)": {"res": (1920, 1080), "preview": (1000, 562), "width_factor": 1.0},
    "9:16 Vertical (1080x1920)": {"res": (1080, 1920), "preview": (450, 800), "width_factor": 0.70}
}

def hex_a_rgb(hex_str):
    hex_str = hex_str.lstrip('#')
    return tuple(int(hex_str[i:i+2], 16) for i in (0, 2, 4))

class SimuladorSubtitulos:
    def __init__(self, root):
        self.root = root
        self.root.title("GABRIEL'S WORK - Text to Subtitles MP4 v3.7")
        self.root.geometry("540x740")
        self.root.resizable(False, False)

        self.escribiendo = False
        self.pausado = False
        self.arrastrando_slider = False
        self.ruta_archivo = ""
        self.bloques_subtitulos = []
        self.tiempos_bloques = []
        self.tiempo_total_segundos = 0
        self.tiempo_original_base = 0
        self.indice_bloque_actual = 0
        self.es_rtl = False
        self.requiere_shaping = False

        self.vel_base = 0.050
        self.pausa_punto = 0.600
        self.pausa_coma = 0.300
        self.tiempo_lectura = 3.0

        self.font_family_gui = "Segoe UI"
        self.font_files = "segoeui.ttf"
        self.font_size = 28
        self.font_size_mp4 = 60
        self.font_size_mp4_actual = 60
        self.ancho_max_px = 1400

        self.color_fondo = "#126E47"
        self.color_texto = "#FFFFFF"

        self.crear_menu_superior()

        self.ventana_proyeccion = tk.Toplevel(self.root)
        self.ventana_proyeccion.title("PREVIEW SCREEN")
        self.ventana_proyeccion.geometry("1000x562")
        self.ventana_proyeccion.configure(bg=self.color_fondo)

        self.root.protocol("WM_DELETE_WINDOW", self.cerrar_aplicacion)
        self.ventana_proyeccion.protocol("WM_DELETE_WINDOW", self.cerrar_aplicacion)

        self.lbl_preview = tk.Label(self.ventana_proyeccion, bg=self.color_fondo)
        self.lbl_preview.pack(fill="both", expand=True)

        frame = ttk.Frame(self.root, padding=15)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="Text Language:", font=("Segoe UI", 9, "bold")).pack(anchor="w")
        self.combo_idioma = ttk.Combobox(frame, values=LISTA_IDIOMAS, state="readonly")
        self.combo_idioma.set("English")
        self.combo_idioma.pack(fill="x", pady=(2, 6))
        self.combo_idioma.bind("<<ComboboxSelected>>", self.al_cambiar_idioma)

        ttk.Label(frame, text="Video Output Format:", font=("Segoe UI", 9, "bold")).pack(anchor="w")
        self.combo_formato = ttk.Combobox(frame, values=list(FORMATOS_VIDEO.keys()), state="readonly")
        self.combo_formato.set("16:9 Horizontal (1920x1080)")
        self.combo_formato.pack(fill="x", pady=(2, 6))
        self.combo_formato.bind("<<ComboboxSelected>>", self.al_cambiar_formato)

        frame_colores = ttk.LabelFrame(frame, text=" Color Customization ", padding=8)
        frame_colores.pack(fill="x", pady=4)

        frame_bg = ttk.Frame(frame_colores)
        frame_bg.pack(fill="x", pady=2)
        ttk.Label(frame_bg, text="Background:", width=12, font=("Segoe UI", 9, "bold")).pack(side="left")
        
        self.btn_muestra_bg = tk.Button(
            frame_bg, bg=self.color_fondo, width=3, relief="solid", bd=1,
            command=self.abrir_paleta_fondo
        )
        self.btn_muestra_bg.pack(side="left", padx=(0, 6))

        self.entry_hex_bg = ttk.Entry(frame_bg, width=10)
        self.entry_hex_bg.insert(0, self.color_fondo)
        self.entry_hex_bg.pack(side="left", padx=(0, 6))
        self.entry_hex_bg.bind("<FocusOut>", self.validar_hex_fondo)
        self.entry_hex_bg.bind("<Return>", self.validar_hex_fondo)

        btn_pick_bg = ttk.Button(frame_bg, text="🎨 Palette", command=self.abrir_paleta_fondo)
        btn_pick_bg.pack(side="left")

        frame_fg = ttk.Frame(frame_colores)
        frame_fg.pack(fill="x", pady=2)
        ttk.Label(frame_fg, text="Text Color:", width=12, font=("Segoe UI", 9, "bold")).pack(side="left")

        self.btn_muestra_fg = tk.Button(
            frame_fg, bg=self.color_texto, width=3, relief="solid", bd=1,
            command=self.abrir_paleta_texto
        )
        self.btn_muestra_fg.pack(side="left", padx=(0, 6))

        self.entry_hex_fg = ttk.Entry(frame_fg, width=10)
        self.entry_hex_fg.insert(0, self.color_texto)
        self.entry_hex_fg.pack(side="left", padx=(0, 6))
        self.entry_hex_fg.bind("<FocusOut>", self.validar_hex_texto)
        self.entry_hex_fg.bind("<Return>", self.validar_hex_texto)

        btn_pick_fg = ttk.Button(frame_fg, text="🎨 Palette", command=self.abrir_paleta_texto)
        btn_pick_fg.pack(side="left")

        self.lbl_archivo = ttk.Label(frame, text="No file selected", wraplength=480)
        self.lbl_archivo.pack(fill="x", pady=(6, 2))

        self.btn_cargar = ttk.Button(frame, text="📂 Select TXT File", command=self.seleccionar_archivo)
        self.btn_cargar.pack(fill="x", pady=4)

        self.frame_tiempo_adj = ttk.LabelFrame(frame, text=" Final Duration Adjustment (±50%) ", padding=8)
        self.frame_tiempo_adj.pack(fill="x", pady=4)

        self.lbl_ritmo_info = ttk.Label(self.frame_tiempo_adj, text="Load a TXT file to enable speed adjustment", font=("Segoe UI", 9))
        self.lbl_ritmo_info.pack(anchor="center", pady=(0, 4))

        self.slider_ritmo_var = tk.DoubleVar(value=0)
        self.slider_ritmo = ttk.Scale(
            self.frame_tiempo_adj, 
            from_=-50, 
            to=50, 
            orient="horizontal", 
            variable=self.slider_ritmo_var,
            command=self.al_mover_slider_ritmo,
            state="disabled"
        )
        self.slider_ritmo.pack(fill="x")

        frame_marcas = ttk.Frame(self.frame_tiempo_adj)
        frame_marcas.pack(fill="x", pady=(2, 0))
        ttk.Label(frame_marcas, text="-50% (Very Fast)", font=("Segoe UI", 8)).pack(side="left")
        ttk.Label(frame_marcas, text="0% (Original)", font=("Segoe UI", 8, "bold")).pack(side="left", expand=True)
        ttk.Label(frame_marcas, text="+50% (Very Slow)", font=("Segoe UI", 8)).pack(side="right")

        ttk.Separator(frame, orient='horizontal').pack(fill='x', pady=4)

        frame_slider = ttk.LabelFrame(frame, text=" Timeline & Progress Control ", padding=8)
        frame_slider.pack(fill="x", pady=2)

        self.slider_var = tk.DoubleVar(value=0)
        self.slider = ttk.Scale(
            frame_slider, 
            from_=0, 
            to=100, 
            orient="horizontal", 
            variable=self.slider_var,
            command=self.al_mover_slider
        )
        self.slider.pack(fill="x")
        self.slider.bind("<ButtonPress-1>", self.al_iniciar_arrastre)
        self.slider.bind("<ButtonRelease-1>", self.al_soltar_arrastre)

        self.lbl_tiempo = ttk.Label(frame_slider, text="00:00 / 00:00 (0%)", font=("Segoe UI", 10, "bold"))
        self.lbl_tiempo.pack(anchor="center", pady=(3, 0))

        self.lbl_progreso = ttk.Label(frame_slider, text="Block: 0 / 0")
        self.lbl_progreso.pack(anchor="e")

        self.btn_iniciar = ttk.Button(frame, text="▶ Live Preview", command=self.iniciar, state="disabled")
        self.btn_iniciar.pack(fill="x", pady=3)

        frame_ctrl = ttk.Frame(frame)
        frame_ctrl.pack(fill="x", pady=2)
        
        self.btn_pausar = ttk.Button(frame_ctrl, text="⏸ Pause", command=self.alternar_pausa, state="disabled")
        self.btn_pausar.pack(side="left", fill="x", expand=True, padx=(0,4))

        self.btn_reiniciar = ttk.Button(frame_ctrl, text="🔄 Reset", command=self.reiniciar, state="disabled")
        self.btn_reiniciar.pack(side="left", fill="x", expand=True)

        ttk.Separator(frame, orient='horizontal').pack(fill='x', pady=4)

        self.btn_exportar = ttk.Button(frame, text="🎬 EXPORT TO MP4 FILE", command=self.exportar_mp4, state="disabled")
        self.btn_exportar.pack(fill="x", ipady=4)

        self.al_cambiar_idioma()

    def es_hex_valido(self, hex_code):
        return bool(re.match(r'^#(?:[0-9a-fA-F]{3}){1,2}$', hex_code))

    def aplicar_color_fondo(self, hex_code):
        self.color_fondo = hex_code.upper()
        self.btn_muestra_bg.configure(bg=self.color_fondo)
        self.ventana_proyeccion.configure(bg=self.color_fondo)
        self.lbl_preview.configure(bg=self.color_fondo)
        self.refrescar_pantalla_actual()

    def aplicar_color_texto(self, hex_code):
        self.color_texto = hex_code.upper()
        self.btn_muestra_fg.configure(bg=self.color_texto)
        self.refrescar_pantalla_actual()

    def abrir_paleta_fondo(self):
        _, hex_color = colorchooser.askcolor(title="Select Background Color", initialcolor=self.color_fondo)
        if hex_color:
            self.entry_hex_bg.delete(0, tk.END)
            self.entry_hex_bg.insert(0, hex_color.upper())
            self.aplicar_color_fondo(hex_color)

    def abrir_paleta_texto(self):
        _, hex_color = colorchooser.askcolor(title="Select Text Color", initialcolor=self.color_texto)
        if hex_color:
            self.entry_hex_fg.delete(0, tk.END)
            self.entry_hex_fg.insert(0, hex_color.upper())
            self.aplicar_color_texto(hex_color)

    def validar_hex_fondo(self, event=None):
        val = self.entry_hex_bg.get().strip()
        if not val.startswith('#'):
            val = '#' + val
        if self.es_hex_valido(val):
            self.entry_hex_bg.delete(0, tk.END)
            self.entry_hex_bg.insert(0, val.upper())
            self.aplicar_color_fondo(val)
        else:
            self.entry_hex_bg.delete(0, tk.END)
            self.entry_hex_bg.insert(0, self.color_fondo)

    def validar_hex_texto(self, event=None):
        val = self.entry_hex_fg.get().strip()
        if not val.startswith('#'):
            val = '#' + val
        if self.es_hex_valido(val):
            self.entry_hex_fg.delete(0, tk.END)
            self.entry_hex_fg.insert(0, val.upper())
            self.aplicar_color_texto(val)
        else:
            self.entry_hex_fg.delete(0, tk.END)
            self.entry_hex_fg.insert(0, self.color_texto)

    def refrescar_pantalla_actual(self):
        if self.bloques_subtitulos and self.indice_bloque_actual < len(self.bloques_subtitulos):
            bloque_logico = self.bloques_subtitulos[self.indice_bloque_actual]
            self.renderizar_frame_unificado(bloque_logico)

    def cerrar_aplicacion(self):
        self.escribiendo = False
        self.pausado = False
        try:
            self.root.destroy()
        except Exception:
            pass

    def crear_menu_superior(self):
        barra_menu = tk.Menu(self.root)
        menu_ayuda = tk.Menu(barra_menu, tearoff=0)
        menu_ayuda.add_command(label="About / Credits", command=self.mostrar_acerca_de)
        barra_menu.add_cascade(label="Help", menu=menu_ayuda)
        self.root.config(menu=barra_menu)

    def mostrar_acerca_de(self):
        ventana_about = tk.Toplevel(self.root)
        ventana_about.title("About - GABRIEL'S WORK Text to Subtitles MP4 v3.7")
        ventana_about.geometry("480x520")
        ventana_about.resizable(False, False)
        ventana_about.configure(bg="#1a202c")
        
        ventana_about.transient(self.root)
        ventana_about.grab_set()

        tk.Label(ventana_about, text="GABRIEL'S WORK Text to Subtitles MP4 v3.7", font=("Segoe UI", 13, "bold"), fg="#ffffff", bg="#1a202c").pack(pady=(15, 2))
        tk.Label(ventana_about, text="Developed by José Galindo", font=("Segoe UI", 10, "bold"), fg="#319795", bg="#1a202c").pack(pady=1)
        tk.Label(ventana_about, text="Pro Content Automation Tool", font=("Segoe UI", 8, "italic"), fg="#a0aec0", bg="#1a202c").pack(pady=(0, 8))

        frame_texto = ttk.Frame(ventana_about)
        frame_texto.pack(padx=15, pady=5, fill="both", expand=True)

        scrollbar = ttk.Scrollbar(frame_texto)
        scrollbar.pack(side="right", fill="y")

        txt_help = tk.Text(
            frame_texto, 
            wrap="word", 
            yscrollcommand=scrollbar.set,
            font=("Segoe UI", 9),
            bg="#2d3748",
            fg="#e2e8f0",
            relief="flat",
            padx=10,
            pady=10
        )
        txt_help.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=txt_help.yview)

        contenido_ayuda = """📋 QUICK USER GUIDE & OVERVIEW
---------------------------------------------------
Text-to-Subtitles MP4 Generator converts plain text (.txt) files into Full HD (1920x1080) and Vertical (9:16) MP4 videos with real pixel-width text wrapping and real-time BiDi shaping.

✨ Key Features:
• Precise BiDi handling for quotes ("), question marks (?), and punctuation.
• Pixel-Accurate Wrap Engine via Pillow measurement.
• Dynamic BiDi/RTL Typing Simulation (Shaping per-frame).
• Selective Arabic Shaping (Distinguishes Hebrew vs Arabic/Persian).
• Unified Preview and MP4 Engine (Zero visual mismatch).
• 76 Supported Languages & Automatic Font Assignment.
• Color Palette Picker: Custom Text & Background Colors.
• Dual Export Formats: Full HD (16:9) & Vertical (9:16).
• Speed Adjustment (±50%) to fit video timelines.
• Local 30 FPS MP4 rendering (No internet required).

© 2026 José Galindo. All rights reserved."""

        txt_help.insert("1.0", contenido_ayuda)
        txt_help.config(state="disabled")

        btn_web = tk.Button(
            ventana_about, 
            text="🌐 Visit GABRIELS.WORK", 
            font=("Segoe UI", 9, "bold"), 
            bg="#319795", 
            fg="white", 
            activebackground="#2b6cb0", 
            activeforeground="white",
            relief="flat", 
            padx=12, 
            pady=5, 
            command=lambda: webbrowser.open("https://gabriels.work"), 
            cursor="hand2"
        )
        btn_web.pack(pady=(8, 2))

    def al_cambiar_formato(self, event=None):
        fmt_info = FORMATOS_VIDEO.get(self.combo_formato.get())
        if fmt_info:
            w, h = fmt_info["preview"]
            self.ventana_proyeccion.geometry(f"{w}x{h}")

            if "9:16" in self.combo_formato.get():
                self.font_size_mp4_actual = int(self.font_size_mp4 * 0.70)
                self.ancho_max_px = int(1080 * 0.88)
            else:
                self.font_size_mp4_actual = self.font_size_mp4
                self.ancho_max_px = int(1920 * 0.88)

            if self.ruta_archivo:
                self.preprocesar_texto()

    def al_cambiar_idioma(self, event=None):
        idioma = self.combo_idioma.get()
        config_encontrada = None
        
        for grupo, datos in CONFIG_IDIOMAS.items():
            if idioma in datos["idiomas"]:
                config_encontrada = datos
                break

        if not config_encontrada:
            return

        self.font_files = config_encontrada["fuente_archivo"]
        self.font_family_gui = config_encontrada["nombre_comun"]
        self.font_size = config_encontrada["size"]
        self.font_size_mp4 = config_encontrada.get("size_mp4", 60)
        self.font_size_mp4_actual = self.font_size_mp4
        self.es_rtl = config_encontrada.get("rtl", False)
        self.requiere_shaping = config_encontrada.get("shaping", False)

        if "9:16" in self.combo_formato.get():
            self.font_size_mp4_actual = int(self.font_size_mp4 * 0.70)
            self.ancho_max_px = int(1080 * 0.88)
        else:
            self.ancho_max_px = int(1920 * 0.88)

        if self.ruta_archivo:
            self.preprocesar_texto()

    def obtener_ruta_fuente_sistema(self, candidatas_fuente):
        windir = os.environ.get("WINDIR", "C:\\Windows")
        if isinstance(candidatas_fuente, str):
            candidatas_fuente = [candidatas_fuente]

        for nombre_archivo in candidatas_fuente:
            ruta_candidata = os.path.join(windir, "Fonts", nombre_archivo)
            if os.path.isfile(ruta_candidata):
                return ruta_candidata
        return None

    def cargar_fuente_pillow(self, tamano_px):
        ruta = self.obtener_ruta_fuente_sistema(self.font_files)
        if not ruta:
            return ImageFont.load_default()
        try:
            if ruta.lower().endswith(".ttc"):
                try:
                    return ImageFont.truetype(ruta, tamano_px, index=0)
                except Exception:
                    return ImageFont.truetype(ruta, tamano_px, index=1)
            else:
                return ImageFont.truetype(ruta, tamano_px)
        except Exception:
            return ImageFont.load_default()

    def normalizar_texto_bidi(self, texto):
        if not self.es_rtl or not texto:
            return texto
        
        texto_limpio = re.sub(r'([\"\'\?\!\:\(\)\[\]\{\}\-\–\—])', r'\u200F\1\u200F', texto)
        return texto_limpio

    def procesar_cadena_bidi(self, texto_logico):
        if not self.es_rtl or not HAS_BIDI or not texto_logico:
            return texto_logico

        try:
            if self.requiere_shaping:
                configuration = {'delete_harakat': False, 'support_ligatures': True}
                reshaper = arabic_reshaper.ArabicReshaper(configuration=configuration)
                texto_reshaped = reshaper.reshape(texto_logico)
                return get_display(texto_reshaped)
            else:
                return get_display(texto_logico)
        except Exception:
            return texto_logico
        
    def seleccionar_archivo(self):
        archivo = filedialog.askopenfilename(
            title="Select Text File",
            filetypes=[("Text Files (*.txt)", "*.txt"), ("All Files", "*.*")]
        )
        if archivo:
            self.ruta_archivo = archivo
            nombre = os.path.basename(archivo)
            self.lbl_archivo.configure(text=f"File: {nombre}")
            
            self.slider_ritmo_var.set(0)
            self.slider_ritmo.configure(state="normal")
            
            self.vel_base = 0.050
            self.pausa_punto = 0.600
            self.pausa_coma = 0.300
            self.tiempo_lectura = 3.0
            
            self.preprocesar_texto()
            self.tiempo_original_base = self.tiempo_total_segundos
            
            self.actualizar_texto_ritmo(0)

            self.btn_iniciar.configure(state="normal")
            self.btn_exportar.configure(state="normal")

    def preprocesar_texto(self):
        try:
            with open(self.ruta_archivo, "r", encoding="utf-8") as file:
                texto_completo = file.read()
        except Exception as e:
            messagebox.showerror("Error", f"Could not read the file:\n{e}")
            return

        lineas_limpias = [l.strip() for l in texto_completo.splitlines() if l.strip() != ""]
        texto_unificado = " ".join(lineas_limpias)

        fuente_medicion = self.cargar_fuente_pillow(self.font_size_mp4_actual)
        img_dummy = Image.new("RGB", (1, 1))
        draw_dummy = ImageDraw.Draw(img_dummy)

        # Detección de idiomas con escritura continua (sin espacios)
        es_script_sin_espacios = self.combo_idioma.get() in ["Chinese", "Japanese", "Korean", "Thai", "Lao"]

        if es_script_sin_espacios:
            unidades = list(texto_unificado.replace(" ", ""))
            separador = ""
        else:
            unidades = texto_unificado.split()
            separador = " "

        renglones_logicos = []
        linea_actual = []

        for unidad in unidades:
            linea_prueba = separador.join(linea_actual + [unidad])
            texto_para_medir = self.procesar_cadena_bidi(linea_prueba)
            bbox = draw_dummy.textbbox((0, 0), texto_para_medir, font=fuente_medicion)
            ancho_px = bbox[2] - bbox[0]

            if ancho_px <= self.ancho_max_px:
                linea_actual.append(unidad)
            else:
                if linea_actual:
                    renglones_logicos.append(separador.join(linea_actual))
                linea_actual = [unidad]

        if linea_actual:
            renglones_logicos.append(separador.join(linea_actual))

        self.bloques_subtitulos = []
        for i in range(0, len(renglones_logicos), 2):
            bloque = renglones_logicos[i:i+2]
            self.bloques_subtitulos.append("\n".join(bloque))

        self.recalcular_tiempos()

    def recalcular_tiempos(self):
        self.tiempos_bloques = []
        frames_acumulados = 0

        for bloque in self.bloques_subtitulos:
            if self.requiere_shaping:
                palabras = bloque.split(' ')
                for idx_p, pal in enumerate(palabras):
                    duracion_palabra = sum(
                        self.pausa_punto if c in SIGNOS_PUNTO else
                        self.pausa_coma if c in SIGNOS_COMA else
                        self.vel_base for c in pal
                    )
                    if idx_p < len(palabras) - 1:
                        duracion_palabra += self.vel_base
                    
                    num_f = int(round(duracion_palabra * FPS))
                    frames_acumulados += max(1, num_f)
            else:
                for car in bloque:
                    if car in SIGNOS_PUNTO:
                        duracion = self.pausa_punto
                    elif car in SIGNOS_COMA:
                        duracion = self.pausa_coma
                    elif car == '\n':
                        duracion = 0.1
                    else:
                        duracion = self.vel_base
                    
                    num_f = int(round(duracion * FPS))
                    frames_acumulados += max(1, num_f)
            
            frames_acumulados += int(round(self.tiempo_lectura * FPS))
            self.tiempos_bloques.append(frames_acumulados / float(FPS))

        self.tiempo_total_segundos = frames_acumulados / float(FPS) if FPS > 0 else 0
        total = len(self.bloques_subtitulos)
        self.slider.configure(to=max(total - 1, 0))
        self.actualizar_etiqueta_progreso(0)

    def al_mover_slider_ritmo(self, val):
        if not self.ruta_archivo or self.tiempo_original_base == 0:
            return

        porcentaje_variacion = float(val)
        delta = 1.0 + (porcentaje_variacion / 100.0)

        self.vel_base = 0.050 * delta
        self.pausa_punto = 0.600 * delta
        self.pausa_coma = 0.300 * delta
        self.tiempo_lectura = 3.0 * delta

        self.recalcular_tiempos()
        self.actualizar_texto_ritmo(porcentaje_variacion)

    def actualizar_texto_ritmo(self, pct):
        fmt_total = self.formatear_tiempo(self.tiempo_total_segundos)
        signo = "+" if pct > 0 else ""
        self.lbl_ritmo_info.configure(
            text=f"Adjustment: {signo}{pct:.1f}%  |  Final Duration: {fmt_total}",
            font=("Segoe UI", 9, "bold")
        )

    def formatear_tiempo(self, segundos):
        horas = int(segundos // 3600)
        minutos = int((segundos % 3600) // 60)
        segs = int(segundos % 60)
        if horas > 0:
            return f"{horas:02d}:{minutos:02d}:{segs:02d}"
        else:
            return f"{minutos:02d}:{segs:02d}"

    def actualizar_etiqueta_progreso(self, indice):
        total = len(self.bloques_subtitulos)
        if total == 0:
            self.lbl_tiempo.configure(text="00:00 / 00:00 (0%)")
            self.lbl_progreso.configure(text="Block: 0 / 0")
            return

        tiempo_actual = self.tiempos_bloques[indice] if indice < len(self.tiempos_bloques) else self.tiempo_total_segundos
        porcentaje = int((tiempo_actual / max(self.tiempo_total_segundos, 1)) * 100)
        
        t_actual_fmt = self.formatear_tiempo(tiempo_actual)
        t_total_fmt = self.formatear_tiempo(self.tiempo_total_segundos)

        self.lbl_tiempo.configure(text=f"{t_actual_fmt} / {t_total_fmt} ({porcentaje}%)")
        self.lbl_progreso.configure(text=f"Block: {indice + 1} / {total}")

    def al_iniciar_arrastre(self, event):
        self.arrastrando_slider = True

    def al_soltar_arrastre(self, event):
        self.arrastrando_slider = False
        if self.bloques_subtitulos:
            nuevo_idx = int(round(self.slider_var.get()))
            self.indice_bloque_actual = nuevo_idx
            bloque_logico = self.bloques_subtitulos[self.indice_bloque_actual]
            self.renderizar_frame_unificado(bloque_logico)

    def al_mover_slider(self, val):
        if self.arrastrando_slider and self.bloques_subtitulos:
            idx = int(round(float(val)))
            self.actualizar_etiqueta_progreso(idx)
            bloque_logico = self.bloques_subtitulos[idx]
            self.renderizar_frame_unificado(bloque_logico)

    def generar_imagen_frame(self, texto_logico, ancho_dest, alto_dest):
        COLOR_FONDO_RGB = hex_a_rgb(self.color_fondo)
        COLOR_TEXTO_RGB = hex_a_rgb(self.color_texto)

        img = Image.new("RGB", (ancho_dest, alto_dest), COLOR_FONDO_RGB)
        if not texto_logico:
            return img

        draw = ImageDraw.Draw(img)

        lineas_logicas = texto_logico.split('\n')
        lineas_visuales = [self.procesar_cadena_bidi(l) for l in lineas_logicas]
        texto_visual_final = "\n".join(lineas_visuales)

        factor_escala = ancho_dest / 1920.0 if "16:9" in self.combo_formato.get() else ancho_dest / 1080.0
        tamano_fuente = max(int(self.font_size_mp4_actual * factor_escala), 12)

        fuente = self.cargar_fuente_pillow(tamano_fuente)

        try:
            bbox = draw.multiline_textbbox((0, 0), texto_visual_final, font=fuente, align="center")
            text_w = bbox[2] - bbox[0]
            text_h = bbox[3] - bbox[1]
        except Exception:
            text_w, text_h = 200, 50

        x = (ancho_dest - text_w) // 2
        y = (alto_dest - text_h) // 2
        d_sombra = max(int(3 * factor_escala), 1)

        for dx, dy in [(-d_sombra,-d_sombra), (d_sombra,-d_sombra), (-d_sombra,d_sombra), (d_sombra,d_sombra)]:
            draw.multiline_text((x+dx, y+dy), texto_visual_final, font=fuente, fill="black", align="center")

        draw.multiline_text((x, y), texto_visual_final, font=fuente, fill=COLOR_TEXTO_RGB, align="center")

        return img

    def renderizar_frame_unificado(self, texto_logico):
        fmt_info = FORMATOS_VIDEO.get(self.combo_formato.get(), {"preview": (1000, 562)})
        w, h = fmt_info["preview"]

        img_pil = self.generar_imagen_frame(texto_logico, w, h)
        img_tk = ImageTk.PhotoImage(img_pil)

        self.lbl_preview.configure(image=img_tk)
        self.lbl_preview.image = img_tk

    def iniciar(self):
        if not self.escribiendo and self.bloques_subtitulos:
            self.escribiendo = True
            self.pausado = False
            self.combo_idioma.configure(state="disabled")
            self.combo_formato.configure(state="disabled")
            self.btn_cargar.configure(state="disabled")
            self.slider_ritmo.configure(state="disabled")
            self.btn_iniciar.configure(state="disabled")
            self.btn_exportar.configure(state="disabled")
            self.btn_pausar.configure(state="normal", text="⏸ Pause")
            self.btn_reiniciar.configure(state="normal")
            
            self.ventana_proyeccion.update_idletasks()
            self.hilo_escritura = threading.Thread(target=self.bucle_escritura, daemon=True)
            self.hilo_escritura.start()

    def alternar_pausa(self):
        self.pausado = not self.pausado
        self.btn_pausar.configure(text="▶ Resume" if self.pausado else "⏸ Pause")

    def reiniciar(self):
        self.escribiendo = False
        self.pausado = False
        self.indice_bloque_actual = 0
        self.slider_var.set(0)
        self.actualizar_etiqueta_progreso(0)
        self.renderizar_frame_unificado("")
        
        self.combo_idioma.configure(state="readonly")
        self.combo_formato.configure(state="readonly")
        self.btn_cargar.configure(state="normal")
        self.slider_ritmo.configure(state="normal" if self.ruta_archivo else "disabled")
        self.btn_iniciar.configure(state="normal" if self.ruta_archivo else "disabled")
        self.btn_exportar.configure(state="normal" if self.ruta_archivo else "disabled")
        self.btn_pausar.configure(state="disabled", text="⏸ Pause")
        self.btn_reiniciar.configure(state="disabled")

    def bucle_escritura(self):
        while self.indice_bloque_actual < len(self.bloques_subtitulos):
            if not self.escribiendo: break

            bloque_logico = self.bloques_subtitulos[self.indice_bloque_actual]

            if not self.arrastrando_slider:
                self.root.after(0, self.slider_var.set, self.indice_bloque_actual)
                self.root.after(0, self.actualizar_etiqueta_progreso, self.indice_bloque_actual)

            if self.requiere_shaping:
                palabras = bloque_logico.split(' ')
                prefijo_logico = ""
                for idx_p, pal in enumerate(palabras):
                    if not self.escribiendo: break
                    
                    prefijo_logico += pal
                    self.root.after(0, self.renderizar_frame_unificado, prefijo_logico)

                    tiempo_palabra = sum(
                        self.pausa_punto if c in SIGNOS_PUNTO else
                        self.pausa_coma if c in SIGNOS_COMA else
                        self.vel_base for c in pal
                    )
                    
                    if idx_p < len(palabras) - 1:
                        tiempo_palabra += self.vel_base
                        prefijo_logico += " "

                    time.sleep(tiempo_palabra)
            else:
                prefijo_logico = ""
                for caracter in bloque_logico:
                    while self.pausado or self.arrastrando_slider:
                        if not self.escribiendo: break
                        time.sleep(0.1)

                    if not self.escribiendo: break

                    prefijo_logico += caracter
                    self.root.after(0, self.renderizar_frame_unificado, prefijo_logico)

                    if caracter in SIGNOS_PUNTO:
                        pausa = self.pausa_punto
                    elif caracter in SIGNOS_COMA:
                        pausa = self.pausa_coma
                    elif caracter == '\n':
                        pausa = 0.1
                    else:
                        pausa = self.vel_base

                    time.sleep(pausa)

            if self.escribiendo:
                time.sleep(self.tiempo_lectura)

            self.indice_bloque_actual += 1

        self.root.after(0, self.reiniciar)

    def exportar_mp4(self):
        if not self.bloques_subtitulos: return

        ruta_salida = filedialog.asksaveasfilename(
            title="Save MP4 Video",
            defaultextension=".mp4",
            filetypes=[("MP4 Video", "*.mp4")]
        )
        if not ruta_salida: return

        self.btn_exportar.configure(state="disabled")
        self.btn_iniciar.configure(state="disabled")
        self.combo_formato.configure(state="disabled")
        self.btn_cargar.configure(state="disabled")
        self.slider_ritmo.configure(state="disabled")

        threading.Thread(target=self._proceso_render_mp4, args=(ruta_salida,), daemon=True).start()

    def _proceso_render_mp4(self, ruta_salida):
        fmt_info = FORMATOS_VIDEO.get(self.combo_formato.get(), {"res": (1920, 1080)})
        ANCHO, ALTO = fmt_info["res"]
        
        try:
            fourcc = cv2.VideoWriter_fourcc(*'avc1')
            out = cv2.VideoWriter(ruta_salida, fourcc, float(FPS), (ANCHO, ALTO))
            if not out.isOpened():
                raise Exception("avc1 not supported")
        except:
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            out = cv2.VideoWriter(ruta_salida, fourcc, float(FPS), (ANCHO, ALTO))

        for idx, bloque_logico in enumerate(self.bloques_subtitulos):
            if self.requiere_shaping:
                palabras = bloque_logico.split(' ')
                prefijo_logico = ""
                for idx_p, pal in enumerate(palabras):
                    prefijo_logico += pal
                    
                    img_pil = self.generar_imagen_frame(prefijo_logico, ANCHO, ALTO)
                    frame_cv = cv2.cvtColor(np.array(img_pil), cv2.COLOR_RGB2BGR)

                    duracion = sum(
                        self.pausa_punto if c in SIGNOS_PUNTO else
                        self.pausa_coma if c in SIGNOS_COMA else
                        self.vel_base for c in pal
                    )

                    if idx_p < len(palabras) - 1:
                        duracion += self.vel_base
                        prefijo_logico += " "

                    num_frames = max(1, int(round(duracion * FPS)))
                    for _ in range(num_frames):
                        out.write(frame_cv)
            else:
                prefijo_logico = ""
                for caracter in bloque_logico:
                    prefijo_logico += caracter
                    
                    img_pil = self.generar_imagen_frame(prefijo_logico, ANCHO, ALTO)
                    frame_cv = cv2.cvtColor(np.array(img_pil), cv2.COLOR_RGB2BGR)

                    if caracter in SIGNOS_PUNTO:
                        duracion = self.pausa_punto
                    elif caracter in SIGNOS_COMA:
                        duracion = self.pausa_coma
                    elif caracter == '\n':
                        duracion = 0.1
                    else:
                        duracion = self.vel_base

                    num_frames = max(1, int(round(duracion * FPS)))
                    for _ in range(num_frames):
                        out.write(frame_cv)

            num_frames_espera = int(round(self.tiempo_lectura * FPS))
            for _ in range(num_frames_espera):
                out.write(frame_cv)

            self.root.after(0, self.slider_var.set, idx)
            self.root.after(0, self.actualizar_etiqueta_progreso, idx)

        out.release()
        
        self.root.after(0, lambda: messagebox.showinfo("Completed!", f"MP4 file successfully exported to:\n{ruta_salida}"))
        self.root.after(0, self.reiniciar)

if __name__ == "__main__":
    root = tk.Tk()
    try:
        style = ttk.Style()
        style.theme_use('clam')
    except:
        pass
        
    app = SimuladorSubtitulos(root)
    root.mainloop()
