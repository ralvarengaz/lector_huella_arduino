#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sistema de Control de Asistencia por Huella Digital
Interfaz Gráfica con Python/Tkinter - VERSIÓN 2.0
Autor: Sistema de Asistencia v2.0
Fecha: 2025-10-18

NUEVA CARACTERÍSTICA:
✅ Pestaña "👥 Usuarios Registrados" con tabla completa

Requisitos:
    pip install pyserial pandas openpyxl

Uso:
    python asistencia_gui_v2.py
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import serial
import serial.tools.list_ports
import threading
import queue
import csv
import os
from datetime import datetime
import time

try:
    import pandas as pd
    PANDAS_AVAILABLE = True
except ImportError:
    PANDAS_AVAILABLE = False
    print("⚠️  pandas no disponible, exportación XLSX deshabilitada")


class AsistenciaApp:
    """Aplicación principal de control de asistencia"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("🔐 Sistema de Control de Asistencia por Huella")
        self.root.geometry("1000x700")
        self.root.resizable(True, True)
        
        # Variables de conexión
        self.serial_conn = None
        self.connected = False
        self.read_thread = None
        self.running = False
        self.message_queue = queue.Queue()
        
        # Archivos de datos
        self.csv_registros = "registros_asistencia.csv"
        self.csv_usuarios = "usuarios.csv"
        self.xlsx_registros = "registros_asistencia.xlsx"
        
        # Diccionario de usuarios (id: nombre)
        self.usuarios = {}
        
        # Inicializar archivos
        self.init_files()
        self.load_usuarios()
        
        # Crear interfaz
        self.create_widgets()
        
        # Iniciar procesamiento de cola de mensajes
        self.process_queue()
        
        # Estilo
        self.setup_styles()
    
    def setup_styles(self):
        """Configura estilos visuales"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Colores
        style.configure('Success.TButton', foreground='green')
        style.configure('Danger.TButton', foreground='red')
        style.configure('Title.TLabel', font=('Arial', 14, 'bold'))
    
    def init_files(self):
        """Inicializa archivos CSV si no existen"""
        # Archivo de registros
        if not os.path.exists(self.csv_registros):
            with open(self.csv_registros, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(['fecha_hora', 'accion', 'resultado', 'id', 
                               'nombre', 'confidence', 'mensaje'])
        
        # Archivo de usuarios
        if not os.path.exists(self.csv_usuarios):
            with open(self.csv_usuarios, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(['id', 'nombre'])
    
    def load_usuarios(self):
        """Carga diccionario de usuarios desde CSV"""
        try:
            with open(self.csv_usuarios, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    self.usuarios[int(row['id'])] = row['nombre']
        except Exception as e:
            print(f"Error cargando usuarios: {e}")
    
    def save_usuario(self, id_usuario, nombre):
        """Guarda o actualiza un usuario"""
        self.usuarios[id_usuario] = nombre
        
        # Reescribir archivo completo
        with open(self.csv_usuarios, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['id', 'nombre'])
            for uid, uname in sorted(self.usuarios.items()):
                writer.writerow([uid, uname])
        
        # Actualizar tabla de usuarios si existe
        if hasattr(self, 'tree_usuarios'):
            self.reload_usuarios()
    
    def delete_usuario(self, id_usuario):
        """Elimina un usuario del registro"""
        if id_usuario in self.usuarios:
            del self.usuarios[id_usuario]
            
            # Reescribir archivo
            with open(self.csv_usuarios, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(['id', 'nombre'])
                for uid, uname in sorted(self.usuarios.items()):
                    writer.writerow([uid, uname])
            
            # Actualizar tabla de usuarios
            if hasattr(self, 'tree_usuarios'):
                self.reload_usuarios()
    
    def log_registro(self, accion, resultado, id_usuario=None, nombre=None, 
                    confidence=None, mensaje=""):
        """Registra evento en CSV y tabla"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Escribir en CSV
        with open(self.csv_registros, 'a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow([timestamp, accion, resultado, id_usuario or '', 
                           nombre or '', confidence or '', mensaje])
        
        # Agregar a tabla visual
        if hasattr(self, 'tree_registros'):
            self.tree_registros.insert('', 0, values=(
                timestamp, accion, resultado, id_usuario or '', 
                nombre or '', confidence or '', mensaje
            ))
        
        # Exportar a XLSX si está disponible
        if PANDAS_AVAILABLE:
            try:
                df = pd.read_csv(self.csv_registros, encoding='utf-8')
                df.to_excel(self.xlsx_registros, index=False, engine='openpyxl')
            except Exception as e:
                print(f"Error exportando XLSX: {e}")
    
    def create_widgets(self):
        """Crea todos los widgets de la interfaz"""
        
        # ===== FRAME SUPERIOR: CONEXIÓN =====
        frame_conn = ttk.LabelFrame(self.root, text="📡 Conexión", padding=10)
        frame_conn.pack(fill='x', padx=10, pady=5)
        
        ttk.Label(frame_conn, text="Puerto COM:").grid(row=0, column=0, padx=5)
        
        self.combo_port = ttk.Combobox(frame_conn, width=15, state='readonly')
        self.combo_port.grid(row=0, column=1, padx=5)
        self.refresh_ports()
        
        self.btn_refresh = ttk.Button(frame_conn, text="🔄 Actualizar", 
                                      command=self.refresh_ports)
        self.btn_refresh.grid(row=0, column=2, padx=5)
        
        self.btn_connect = ttk.Button(frame_conn, text="🔌 Conectar", 
                                      command=self.toggle_connection)
        self.btn_connect.grid(row=0, column=3, padx=5)
        
        self.lbl_status = ttk.Label(frame_conn, text="⚫ Desconectado", 
                                    foreground="red", font=('Arial', 10, 'bold'))
        self.lbl_status.grid(row=0, column=4, padx=20)
        
        # ===== NOTEBOOK (PESTAÑAS) =====
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Pestaña 1: Enrolar
        self.create_enroll_tab()
        
        # Pestaña 2: Marcar Asistencia
        self.create_verify_tab()
        
        # Pestaña 3: Usuarios Registrados (NUEVA)
        self.create_users_tab()
        
        # Pestaña 4: Administrar
        self.create_admin_tab()
        
        # Pestaña 5: Registros
        self.create_records_tab()
        
        # Pestaña 6: Log Serial
        self.create_log_tab()
    
    def create_enroll_tab(self):
        """Pestaña de enrolamiento"""
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="👤 Enrolar Huella")
        
        # Frame central
        frame = ttk.Frame(tab, padding=20)
        frame.pack(expand=True)
        
        ttk.Label(frame, text="📝 Registrar Nueva Huella", 
                 style='Title.TLabel').grid(row=0, column=0, columnspan=2, pady=20)
        
        ttk.Label(frame, text="ID Usuario (1-255):").grid(row=1, column=0, 
                                                          sticky='e', padx=5, pady=5)
        self.entry_enroll_id = ttk.Entry(frame, width=30)
        self.entry_enroll_id.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(frame, text="Nombre Completo:").grid(row=2, column=0, 
                                                       sticky='e', padx=5, pady=5)
        self.entry_enroll_name = ttk.Entry(frame, width=30)
        self.entry_enroll_name.grid(row=2, column=1, padx=5, pady=5)
        
        self.btn_enroll = ttk.Button(frame, text="✅ Iniciar Enrolamiento", 
                                     command=self.enroll_finger)
        self.btn_enroll.grid(row=3, column=0, columnspan=2, pady=20)
        
        # Estado del enrolamiento
        ttk.Label(frame, text="Estado:").grid(row=4, column=0, sticky='ne', 
                                             padx=5, pady=5)
        self.text_enroll_status = scrolledtext.ScrolledText(frame, width=50, 
                                                            height=10, wrap=tk.WORD)
        self.text_enroll_status.grid(row=4, column=1, padx=5, pady=5)
    
    def create_verify_tab(self):
        """Pestaña de verificación/marcado"""
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="✅ Marcar Asistencia")
        
        frame = ttk.Frame(tab, padding=20)
        frame.pack(expand=True)
        
        ttk.Label(frame, text="✅ Verificar Huella y Marcar", 
                 style='Title.TLabel').pack(pady=20)
        
        ttk.Label(frame, text="Coloque el dedo en el sensor cuando presione el botón", 
                 font=('Arial', 11)).pack(pady=10)
        
        self.btn_verify = ttk.Button(frame, text="👆 Marcar Asistencia Ahora", 
                                     command=self.verify_finger)
        self.btn_verify.pack(pady=20)
        
        # Resultado
        ttk.Label(frame, text="Resultado:").pack(pady=5)
        self.text_verify_result = scrolledtext.ScrolledText(frame, width=60, 
                                                            height=12, wrap=tk.WORD)
        self.text_verify_result.pack(pady=5, padx=20)
    
    def create_users_tab(self):
        """Pestaña de usuarios registrados (NUEVA)"""
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="👥 Usuarios Registrados")
        
        # Frame superior con título y botones
        frame_header = ttk.Frame(tab, padding=10)
        frame_header.pack(fill='x')
        
        ttk.Label(frame_header, text="👥 Lista de Usuarios Registrados", 
                 style='Title.TLabel').pack(side='left', padx=10)
        
        # Botones de acción
        frame_buttons = ttk.Frame(frame_header)
        frame_buttons.pack(side='right')
        
        ttk.Button(frame_buttons, text="🔄 Recargar", 
                  command=self.reload_usuarios).pack(side='left', padx=5)
        
        ttk.Button(frame_buttons, text="📥 Exportar Lista", 
                  command=self.export_usuarios).pack(side='left', padx=5)
        
        # Label con contador
        self.lbl_user_count = ttk.Label(frame_header, text="Total: 0 usuarios", 
                                       font=('Arial', 10, 'bold'), 
                                       foreground='blue')
        self.lbl_user_count.pack(side='left', padx=20)
        
        # Frame para la tabla
        frame_tree = ttk.Frame(tab)
        frame_tree.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Scrollbars
        scroll_y = ttk.Scrollbar(frame_tree, orient='vertical')
        scroll_x = ttk.Scrollbar(frame_tree, orient='horizontal')
        
        # Tabla de usuarios
        columns = ('id', 'nombre', 'fecha_registro')
        
        self.tree_usuarios = ttk.Treeview(frame_tree, columns=columns, 
                                         show='headings', 
                                         yscrollcommand=scroll_y.set,
                                         xscrollcommand=scroll_x.set)
        
        scroll_y.config(command=self.tree_usuarios.yview)
        scroll_x.config(command=self.tree_usuarios.xview)
        
        # Configurar columnas
        self.tree_usuarios.heading('id', text='ID')
        self.tree_usuarios.heading('nombre', text='Nombre Completo')
        self.tree_usuarios.heading('fecha_registro', text='Fecha de Registro')
        
        self.tree_usuarios.column('id', width=80, anchor='center')
        self.tree_usuarios.column('nombre', width=300, anchor='w')
        self.tree_usuarios.column('fecha_registro', width=180, anchor='center')
        
        # Alternar colores de filas
        self.tree_usuarios.tag_configure('oddrow', background='#f0f0f0')
        self.tree_usuarios.tag_configure('evenrow', background='white')
        
        # Doble click para ver detalles
        self.tree_usuarios.bind('<Double-1>', self.show_user_details)
        
        # Empaquetar
        self.tree_usuarios.grid(row=0, column=0, sticky='nsew')
        scroll_y.grid(row=0, column=1, sticky='ns')
        scroll_x.grid(row=1, column=0, sticky='ew')
        
        frame_tree.rowconfigure(0, weight=1)
        frame_tree.columnconfigure(0, weight=1)
        
        # Frame inferior con información
        frame_info = ttk.Frame(tab, padding=10)
        frame_info.pack(fill='x')
        
        ttk.Label(frame_info, text="💡 Tip: Doble click en un usuario para ver detalles", 
                 font=('Arial', 9, 'italic'), 
                 foreground='gray').pack(side='left')
        
        # Cargar usuarios
        self.reload_usuarios()
    
    def create_admin_tab(self):
        """Pestaña de administración"""
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="⚙️ Administrar")
        
        frame = ttk.Frame(tab, padding=20)
        frame.pack(expand=True)
        
        ttk.Label(frame, text="⚙️ Administración de Huellas", 
                 style='Title.TLabel').grid(row=0, column=0, columnspan=2, pady=20)
        
        # Eliminar por ID
        ttk.Label(frame, text="Eliminar huella por ID:", 
                 font=('Arial', 11, 'bold')).grid(row=1, column=0, columnspan=2, 
                                                 pady=(20, 10))
        
        ttk.Label(frame, text="ID Usuario:").grid(row=2, column=0, sticky='e', 
                                                  padx=5, pady=5)
        self.entry_delete_id = ttk.Entry(frame, width=30)
        self.entry_delete_id.grid(row=2, column=1, padx=5, pady=5)
        
        self.btn_delete = ttk.Button(frame, text="🗑️ Eliminar Huella", 
                                     command=self.delete_finger)
        self.btn_delete.grid(row=3, column=0, columnspan=2, pady=10)
        
        # Separador
        ttk.Separator(frame, orient='horizontal').grid(row=4, column=0, 
                                                      columnspan=2, sticky='ew', 
                                                      pady=20)
        
        # Borrar todo
        ttk.Label(frame, text="⚠️ Zona Peligrosa", font=('Arial', 11, 'bold'), 
                 foreground='red').grid(row=5, column=0, columnspan=2, pady=10)
        
        self.btn_clear = ttk.Button(frame, text="💣 Borrar TODA la Base de Datos", 
                                    command=self.clear_database, 
                                    style='Danger.TButton')
        self.btn_clear.grid(row=6, column=0, columnspan=2, pady=10)
        
        ttk.Label(frame, text="(Esta acción no se puede deshacer)", 
                 foreground='red').grid(row=7, column=0, columnspan=2)
    
    def create_records_tab(self):
        """Pestaña de registros"""
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="📊 Registros")
        
        # Botón exportar
        frame_btn = ttk.Frame(tab)
        frame_btn.pack(fill='x', padx=10, pady=5)
        
        ttk.Button(frame_btn, text="📥 Exportar CSV", 
                  command=self.export_csv).pack(side='left', padx=5)
        
        if PANDAS_AVAILABLE:
            ttk.Button(frame_btn, text="📊 Exportar XLSX", 
                      command=self.export_xlsx).pack(side='left', padx=5)
        
        ttk.Button(frame_btn, text="🔄 Recargar", 
                  command=self.reload_records).pack(side='left', padx=5)
        
        # Tabla de registros
        frame_tree = ttk.Frame(tab)
        frame_tree.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Scrollbars
        scroll_y = ttk.Scrollbar(frame_tree, orient='vertical')
        scroll_x = ttk.Scrollbar(frame_tree, orient='horizontal')
        
        columns = ('fecha_hora', 'accion', 'resultado', 'id', 'nombre', 
                  'confidence', 'mensaje')
        
        self.tree_registros = ttk.Treeview(frame_tree, columns=columns, 
                                          show='headings', 
                                          yscrollcommand=scroll_y.set,
                                          xscrollcommand=scroll_x.set)
        
        scroll_y.config(command=self.tree_registros.yview)
        scroll_x.config(command=self.tree_registros.xview)
        
        # Configurar columnas
        self.tree_registros.heading('fecha_hora', text='Fecha/Hora')
        self.tree_registros.heading('accion', text='Acción')
        self.tree_registros.heading('resultado', text='Resultado')
        self.tree_registros.heading('id', text='ID')
        self.tree_registros.heading('nombre', text='Nombre')
        self.tree_registros.heading('confidence', text='Confidence')
        self.tree_registros.heading('mensaje', text='Mensaje')
        
        self.tree_registros.column('fecha_hora', width=150)
        self.tree_registros.column('accion', width=100)
        self.tree_registros.column('resultado', width=80)
        self.tree_registros.column('id', width=50)
        self.tree_registros.column('nombre', width=150)
        self.tree_registros.column('confidence', width=80)
        self.tree_registros.column('mensaje', width=200)
        
        # Empaquetar
        self.tree_registros.grid(row=0, column=0, sticky='nsew')
        scroll_y.grid(row=0, column=1, sticky='ns')
        scroll_x.grid(row=1, column=0, sticky='ew')
        
        frame_tree.rowconfigure(0, weight=1)
        frame_tree.columnconfigure(0, weight=1)
        
        # Cargar registros existentes
        self.reload_records()
    
    def create_log_tab(self):
        """Pestaña de log serial"""
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="📜 Log Serial")
        
        frame = ttk.Frame(tab, padding=10)
        frame.pack(fill='both', expand=True)
        
        ttk.Label(frame, text="Comunicación Serial en Tiempo Real:", 
                 font=('Arial', 11, 'bold')).pack(anchor='w', pady=5)
        
        self.text_log = scrolledtext.ScrolledText(frame, width=100, height=30, 
                                                  wrap=tk.WORD, 
                                                  font=('Consolas', 9))
        self.text_log.pack(fill='both', expand=True)
        
        # Botón limpiar log
        ttk.Button(frame, text="🗑️ Limpiar Log", 
                  command=lambda: self.text_log.delete(1.0, tk.END)).pack(pady=5)
    
    # ===== FUNCIONES NUEVAS PARA USUARIOS =====
    
    def reload_usuarios(self):
        """Recarga tabla de usuarios desde CSV"""
        # Limpiar tabla
        for item in self.tree_usuarios.get_children():
            self.tree_usuarios.delete(item)
        
        # Recargar diccionario
        self.load_usuarios()
        
        # Obtener fechas de registro (del archivo de registros)
        fechas_registro = {}
        try:
            with open(self.csv_registros, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if row['accion'] == 'ENROLL' and row['resultado'] == 'OK':
                        id_usuario = int(row['id']) if row['id'] else 0
                        if id_usuario and id_usuario not in fechas_registro:
                            fechas_registro[id_usuario] = row['fecha_hora']
        except Exception as e:
            print(f"Error leyendo fechas: {e}")
        
        # Insertar usuarios ordenados por ID
        row_num = 0
        for id_usuario, nombre in sorted(self.usuarios.items()):
            fecha = fechas_registro.get(id_usuario, "Desconocida")
            
            # Alternar colores
            tag = 'evenrow' if row_num % 2 == 0 else 'oddrow'
            
            self.tree_usuarios.insert('', 'end', 
                                     values=(id_usuario, nombre, fecha),
                                     tags=(tag,))
            row_num += 1
        
        # Actualizar contador
        total = len(self.usuarios)
        self.lbl_user_count.config(text=f"Total: {total} usuario{'s' if total != 1 else ''}")
    
    def show_user_details(self, event):
        """Muestra detalles de un usuario al hacer doble click"""
        selection = self.tree_usuarios.selection()
        if not selection:
            return
        
        item = self.tree_usuarios.item(selection[0])
        values = item['values']
        
        if not values:
            return
        
        id_usuario = values[0]
        nombre = values[1]
        fecha_registro = values[2]
        
        # Contar asistencias
        asistencias = 0
        ultima_asistencia = "Nunca"
        
        try:
            with open(self.csv_registros, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if row['accion'] == 'MARCAR' and row['resultado'] == 'OK':
                        if row['id'] and int(row['id']) == id_usuario:
                            asistencias += 1
                            ultima_asistencia = row['fecha_hora']
        except Exception as e:
            print(f"Error contando asistencias: {e}")
        
        # Mostrar ventana de detalles
        detail_window = tk.Toplevel(self.root)
        detail_window.title(f"Detalles de Usuario - ID {id_usuario}")
        detail_window.geometry("400x300")
        detail_window.resizable(False, False)
        
        frame = ttk.Frame(detail_window, padding=20)
        frame.pack(fill='both', expand=True)
        
        ttk.Label(frame, text=f"👤 Detalles del Usuario", 
                 font=('Arial', 14, 'bold')).pack(pady=10)
        
        # Información
        info_frame = ttk.Frame(frame)
        info_frame.pack(fill='both', expand=True, pady=10)
        
        ttk.Label(info_frame, text="ID:", font=('Arial', 10, 'bold')).grid(
            row=0, column=0, sticky='e', padx=5, pady=5)
        ttk.Label(info_frame, text=str(id_usuario), font=('Arial', 10)).grid(
            row=0, column=1, sticky='w', padx=5, pady=5)
        
        ttk.Label(info_frame, text="Nombre:", font=('Arial', 10, 'bold')).grid(
            row=1, column=0, sticky='e', padx=5, pady=5)
        ttk.Label(info_frame, text=nombre, font=('Arial', 10)).grid(
            row=1, column=1, sticky='w', padx=5, pady=5)
        
        ttk.Label(info_frame, text="Registrado:", font=('Arial', 10, 'bold')).grid(
            row=2, column=0, sticky='e', padx=5, pady=5)
        ttk.Label(info_frame, text=fecha_registro, font=('Arial', 10)).grid(
            row=2, column=1, sticky='w', padx=5, pady=5)
        
        ttk.Label(info_frame, text="Asistencias:", font=('Arial', 10, 'bold')).grid(
            row=3, column=0, sticky='e', padx=5, pady=5)
        ttk.Label(info_frame, text=str(asistencias), font=('Arial', 10)).grid(
            row=3, column=1, sticky='w', padx=5, pady=5)
        
        ttk.Label(info_frame, text="Última asistencia:", font=('Arial', 10, 'bold')).grid(
            row=4, column=0, sticky='e', padx=5, pady=5)
        ttk.Label(info_frame, text=ultima_asistencia, font=('Arial', 10)).grid(
            row=4, column=1, sticky='w', padx=5, pady=5)
        
        # Botón cerrar
        ttk.Button(frame, text="Cerrar", 
                  command=detail_window.destroy).pack(pady=10)
    
    def export_usuarios(self):
        """Exporta lista de usuarios a CSV"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"usuarios_export_{timestamp}.csv"
            
            with open(filename, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(['ID', 'Nombre', 'Fecha de Registro'])
                
                # Obtener fechas de registro
                fechas_registro = {}
                try:
                    with open(self.csv_registros, 'r', encoding='utf-8') as fr:
                        reader = csv.DictReader(fr)
                        for row in reader:
                            if row['accion'] == 'ENROLL' and row['resultado'] == 'OK':
                                id_usuario = int(row['id']) if row['id'] else 0
                                if id_usuario and id_usuario not in fechas_registro:
                                    fechas_registro[id_usuario] = row['fecha_hora']
                except:
                    pass
                
                # Escribir usuarios
                for id_usuario, nombre in sorted(self.usuarios.items()):
                    fecha = fechas_registro.get(id_usuario, "Desconocida")
                    writer.writerow([id_usuario, nombre, fecha])
            
            messagebox.showinfo("Exportación Exitosa", 
                              f"Lista exportada a:\n\n{os.path.abspath(filename)}")
        
        except Exception as e:
            messagebox.showerror("Error", f"Error exportando:\n{e}")
    
    # ===== FUNCIONES DE CONEXIÓN =====
    
    def refresh_ports(self):
        """Actualiza lista de puertos COM disponibles"""
        ports = serial.tools.list_ports.comports()
        port_list = [port.device for port in ports]
        self.combo_port['values'] = port_list
        if port_list and not self.combo_port.get():
            self.combo_port.current(0)
    
    def toggle_connection(self):
        """Conecta o desconecta del Arduino"""
        if self.connected:
            self.disconnect()
        else:
            self.connect()
    
    def connect(self):
        """Establece conexión serial"""
        port = self.combo_port.get()
        if not port:
            messagebox.showerror("Error", "Seleccione un puerto COM")
            return
        
        try:
            self.serial_conn = serial.Serial(port, 115200, timeout=1)
            time.sleep(2)  # Esperar reset de Arduino
            
            self.connected = True
            self.running = True
            
            # Iniciar thread de lectura
            self.read_thread = threading.Thread(target=self.read_serial, daemon=True)
            self.read_thread.start()
            
            # Actualizar UI
            self.lbl_status.config(text="🟢 Conectado", foreground="green")
            self.btn_connect.config(text="🔌 Desconectar")
            self.combo_port.config(state='disabled')
            
            # Enviar PING
            self.send_command("PING")
            self.log_message("✅ Conectado a " + port)
            
        except Exception as e:
            messagebox.showerror("Error de Conexión", f"No se pudo conectar:\n{e}")
            self.connected = False
    
    def disconnect(self):
        """Cierra conexión serial"""
        self.running = False
        
        if self.serial_conn and self.serial_conn.is_open:
            self.serial_conn.close()
        
        self.connected = False
        self.lbl_status.config(text="⚫ Desconectado", foreground="red")
        self.btn_connect.config(text="🔌 Conectar")
        self.combo_port.config(state='readonly')
        self.log_message("❌ Desconectado")
    
    def send_command(self, command):
        """Envía comando al Arduino"""
        if not self.connected or not self.serial_conn:
            messagebox.showwarning("Advertencia", "No hay conexión con Arduino")
            return False
        
        try:
            cmd = command + "\n"
            self.serial_conn.write(cmd.encode('utf-8'))
            self.log_message(f"📤 TX: {command}")
            return True
        except Exception as e:
            messagebox.showerror("Error", f"Error enviando comando:\n{e}")
            return False
    
    def read_serial(self):
        """Lee continuamente del puerto serial (thread)"""
        while self.running:
            try:
                if self.serial_conn and self.serial_conn.in_waiting > 0:
                    line = self.serial_conn.readline().decode('utf-8', 
                                                             errors='ignore').strip()
                    if line:
                        self.message_queue.put(line)
            except Exception as e:
                print(f"Error leyendo serial: {e}")
                break
            time.sleep(0.05)
    
    def process_queue(self):
        """Procesa mensajes de la cola (main thread)"""
        try:
            while not self.message_queue.empty():
                message = self.message_queue.get_nowait()
                self.handle_message(message)
        except queue.Empty:
            pass
        finally:
            self.root.after(100, self.process_queue)
    
    def handle_message(self, message):
        """Procesa mensajes recibidos del Arduino"""
        self.log_message(f"📥 RX: {message}")
        
        # Parsear mensaje
        parts = message.split(',')
        cmd = parts[0] if parts else ""
        
        if cmd == "STATUS":
            status_msg = ','.join(parts[1:]) if len(parts) > 1 else ""
            self.append_enroll_status(status_msg)
            self.append_verify_result(status_msg)
            
        elif cmd == "ENROLL_OK":
            id_usuario = int(parts[1]) if len(parts) > 1 else 0
            nombre = self.entry_enroll_name.get().strip()
            
            self.save_usuario(id_usuario, nombre)
            self.log_registro("ENROLL", "OK", id_usuario, nombre, 
                            mensaje="Huella enrolada exitosamente")
            
            self.append_enroll_status(f"\n✅ ¡ÉXITO! Usuario {id_usuario} - {nombre} enrolado\n")
            messagebox.showinfo("Éxito", f"Huella enrolada:\nID: {id_usuario}\nNombre: {nombre}")
            
        elif cmd == "ENROLL_FAIL":
            codigo = parts[1] if len(parts) > 1 else "desconocido"
            self.log_registro("ENROLL", "FAIL", mensaje=f"Código error: {codigo}")
            self.append_enroll_status(f"\n❌ ERROR: Enrolamiento falló (código {codigo})\n")
            messagebox.showerror("Error", f"Enrolamiento falló.\nCódigo: {codigo}")
            
        elif cmd == "VERIFY_OK":
            id_usuario = int(parts[1]) if len(parts) > 1 else 0
            confidence = parts[2] if len(parts) > 2 else ""
            nombre = self.usuarios.get(id_usuario, "Desconocido")
            
            self.log_registro("MARCAR", "OK", id_usuario, nombre, confidence, 
                            "Asistencia marcada")
            
            result_text = (f"✅ HUELLA VERIFICADA\n\n"
                          f"ID: {id_usuario}\n"
                          f"Nombre: {nombre}\n"
                          f"Confidence: {confidence}\n"
                          f"Hora: {datetime.now().strftime('%H:%M:%S')}")
            
            self.text_verify_result.delete(1.0, tk.END)
            self.text_verify_result.insert(1.0, result_text)
            messagebox.showinfo("✅ Verificado", f"Asistencia marcada:\n{nombre} (ID {id_usuario})")
            
        elif cmd == "VERIFY_FAIL":
            motivo = ','.join(parts[1:]) if len(parts) > 1 else "No reconocido"
            self.log_registro("MARCAR", "FAIL", mensaje=motivo)
            
            result_text = f"❌ VERIFICACIÓN FALLIDA\n\n{motivo}"
            self.text_verify_result.delete(1.0, tk.END)
            self.text_verify_result.insert(1.0, result_text)
            messagebox.showwarning("No Reconocido", "La huella no coincide con ningún registro")
            
        elif cmd == "DELETE_OK":
            id_usuario = int(parts[1]) if len(parts) > 1 else 0
            self.delete_usuario(id_usuario)
            self.log_registro("DELETE", "OK", id_usuario, mensaje="Huella eliminada")
            messagebox.showinfo("Eliminado", f"Huella ID {id_usuario} eliminada correctamente")
            
        elif cmd == "DELETE_FAIL":
            codigo = parts[1] if len(parts) > 1 else "desconocido"
            self.log_registro("DELETE", "FAIL", mensaje=f"Código error: {codigo}")
            messagebox.showerror("Error", f"No se pudo eliminar.\nCódigo: {codigo}")
            
        elif cmd == "CLEAR_OK":
            # Limpiar también usuarios locales
            self.usuarios.clear()
            with open(self.csv_usuarios, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(['id', 'nombre'])
            
            self.reload_usuarios()
            self.log_registro("CLEAR", "OK", mensaje="Base de datos borrada completamente")
            messagebox.showinfo("Borrado", "Toda la base de datos ha sido eliminada")
            
        elif cmd == "ERROR":
            error_msg = ','.join(parts[1:]) if len(parts) > 1 else "Error desconocido"
            self.log_registro("ERROR", "FAIL", mensaje=error_msg)
            messagebox.showerror("Error", error_msg)
    
    def log_message(self, message):
        """Agrega mensaje al log serial"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.text_log.insert(tk.END, f"[{timestamp}] {message}\n")
        self.text_log.see(tk.END)
    
    def append_enroll_status(self, text):
        """Agrega texto al estado de enrolamiento"""
        self.text_enroll_status.insert(tk.END, text + "\n")
        self.text_enroll_status.see(tk.END)
    
    def append_verify_result(self, text):
        """Agrega texto al resultado de verificación"""
        current = self.text_verify_result.get(1.0, tk.END).strip()
        if "HUELLA VERIFICADA" not in current and "VERIFICACIÓN FALLIDA" not in current:
            self.text_verify_result.insert(tk.END, text + "\n")
            self.text_verify_result.see(tk.END)
    
    # ===== FUNCIONES DE ACCIONES =====
    
    def enroll_finger(self):
        """Inicia proceso de enrolamiento"""
        if not self.connected:
            messagebox.showwarning("Advertencia", "Conecte el dispositivo primero")
            return
        
        id_str = self.entry_enroll_id.get().strip()
        nombre = self.entry_enroll_name.get().strip()
        
        if not id_str or not nombre:
            messagebox.showwarning("Advertencia", "Complete ID y Nombre")
            return
        
        try:
            id_usuario = int(id_str)
            if id_usuario < 1 or id_usuario > 255:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "ID debe ser un número entre 1 y 255")
            return
        
        # Limpiar estado previo
        self.text_enroll_status.delete(1.0, tk.END)
        self.append_enroll_status(f"Iniciando enrolamiento de {nombre} (ID {id_usuario})...\n")
        
        # Enviar comando
        self.send_command(f"ENROLL,{id_usuario},{nombre}")
    
    def verify_finger(self):
        """Inicia verificación de huella"""
        if not self.connected:
            messagebox.showwarning("Advertencia", "Conecte el dispositivo primero")
            return
        
        self.text_verify_result.delete(1.0, tk.END)
        self.text_verify_result.insert(1.0, "⏳ Esperando huella...\n")
        
        self.send_command("VERIFY")
    
    def delete_finger(self):
        """Elimina huella por ID"""
        if not self.connected:
            messagebox.showwarning("Advertencia", "Conecte el dispositivo primero")
            return
        
        id_str = self.entry_delete_id.get().strip()
        
        if not id_str:
            messagebox.showwarning("Advertencia", "Ingrese un ID")
            return
        
        try:
            id_usuario = int(id_str)
        except ValueError:
            messagebox.showerror("Error", "ID debe ser un número")
            return
        
        # Confirmación
        confirm = messagebox.askyesno("Confirmar", 
                                     f"¿Eliminar huella ID {id_usuario}?")
        if confirm:
            self.send_command(f"DELETE,{id_usuario}")
    
    def clear_database(self):
        """Borra toda la base de datos"""
        if not self.connected:
            messagebox.showwarning("Advertencia", "Conecte el dispositivo primero")
            return
        
        # Confirmación doble
        confirm1 = messagebox.askyesno("⚠️ ADVERTENCIA", 
                                      "¿Está SEGURO de borrar TODAS las huellas?\n\n"
                                      "Esta acción NO se puede deshacer.",
                                      icon='warning')
        if not confirm1:
            return
        
        confirm2 = messagebox.askyesno("⚠️ ÚLTIMA CONFIRMACIÓN", 
                                      "Esta es su última oportunidad.\n\n"
                                      "¿Realmente desea BORRAR TODO?",
                                      icon='warning')
        if confirm2:
            self.send_command("CLEAR")
    
    def reload_records(self):
        """Recarga registros desde CSV"""
        # Limpiar tabla
        for item in self.tree_registros.get_children():
            self.tree_registros.delete(item)
        
        # Leer CSV
        try:
            with open(self.csv_registros, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                rows = list(reader)
                
                # Insertar en orden inverso (más recientes primero)
                for row in reversed(rows):
                    self.tree_registros.insert('', 0, values=(
                        row['fecha_hora'],
                        row['accion'],
                        row['resultado'],
                        row['id'],
                        row['nombre'],
                        row['confidence'],
                        row['mensaje']
                    ))
        except Exception as e:
            messagebox.showerror("Error", f"Error cargando registros:\n{e}")
    
    def export_csv(self):
        """Informa sobre archivo CSV"""
        messagebox.showinfo("Exportar CSV", 
                          f"Los registros se guardan automáticamente en:\n\n"
                          f"{os.path.abspath(self.csv_registros)}")
    
    def export_xlsx(self):
        """Exporta a Excel"""
        if not PANDAS_AVAILABLE:
            messagebox.showwarning("No Disponible", 
                                  "Instale pandas y openpyxl:\n\n"
                                  "pip install pandas openpyxl")
            return
        
        try:
            df = pd.read_csv(self.csv_registros, encoding='utf-8')
            df.to_excel(self.xlsx_registros, index=False, engine='openpyxl')
            messagebox.showinfo("Éxito", 
                              f"Exportado a:\n\n{os.path.abspath(self.xlsx_registros)}")
        except Exception as e:
            messagebox.showerror("Error", f"Error exportando:\n{e}")


def main():
    """Función principal"""
    root = tk.Tk()
    app = AsistenciaApp(root)
    
    # Manejo de cierre
    def on_closing():
        if app.connected:
            app.disconnect()
        root.destroy()
    
    root.protocol("WM_DELETE_WINDOW", on_closing)
    root.mainloop()


if __name__ == "__main__":
    main()