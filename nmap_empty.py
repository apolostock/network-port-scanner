import socket
import tkinter as tk
from tkinter import scrolledtext
import threading


def obtener_mi_ip():
    try:
        
        s_deteccion = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s_deteccion.connect(("8.8.8.8", 80))
        ip_detectada = s_deteccion.getsockname()[0]
        s_deteccion.close()
        return ip_detectada
    except Exception:
       
        try:
            return socket.gethostbyname(socket.gethostname())
        except:
            return "127.0.0.1" 


def iniciar_escaneo():
    pantalla_digital.delete('1.0', tk.END)
    ip = entrada_ip.get()
    
    pantalla_digital.insert(tk.END, f"📡 Conectando a antena virtual...\n")
    pantalla_digital.insert(tk.END, f"🕵️‍♂️ Auditando IP: {ip}\n")
    pantalla_digital.insert(tk.END, "-----------------------------------------\n")
    
    puertos = [135, 139, 445, 3389, 80, 443]
    
    for puerto in puertos:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.2)
        resultado = s.connect_ex((ip, puerto))
        
        if resultado == 0:
            pantalla_digital.insert(tk.END, f"🔥 [+] PUERTO {puerto}: ABIERTO\n", "abierto")
        else:
            pantalla_digital.insert(tk.END, f"❌ [-] Puerto {puerto}: Cerrado\n", "cerrado")
        
        s.close()
        pantalla_digital.see(tk.END)
        
    pantalla_digital.insert(tk.END, "-----------------------------------------\n")
    pantalla_digital.insert(tk.END, "✅ ANALISIS PERIMETRAL FINALIZADO.")

def ejecutar_en_hilo():
    hilo = threading.Thread(target=iniciar_escaneo)
    hilo.start()


ventana = tk.Tk()
ventana.title("CYBER-SCANNER TERMINAL v1.1")
ventana.geometry("450x550")
ventana.configure(bg="#1c1c1c")

titulo = tk.Label(ventana, text="⚡ PANEL DE CONTROL DE RED ⚡", bg="#1c1c1c", fg="#00FF00", font=("Courier", 14, "bold"))
titulo.pack(pady=15)

marco_ip = tk.Frame(ventana, bg="#1c1c1c")
marco_ip.pack(pady=5)

etiqueta_ip = tk.Label(marco_ip, text="TARGET IP:", bg="#1c1c1c", fg="#ffffff", font=("Courier", 11, "bold"))
etiqueta_ip.pack(side=tk.LEFT, padx=5)

entrada_ip = tk.Entry(marco_ip, font=("Courier", 11), bg="#2d2d2d", fg="#00FF00", insertbackground="#00FF00", width=15)


ip_automatica = obtener_mi_ip()
entrada_ip.insert(0, ip_automatica) 

entrada_ip.pack(side=tk.LEFT, padx=5)

boton_escanear = tk.Button(ventana, text="LANZAR ESCANEO", font=("Courier", 11, "bold"), bg="#00FF00", fg="#000000", 
                           activebackground="#00aa00", command=ejecutar_en_hilo, cursor="hand2", bd=4)
boton_escanear.pack(pady=15)

pantalla_digital = scrolledtext.ScrolledText(ventana, width=45, height=18, font=("Courier", 10), bg="#000000", fg="#00FF00")
pantalla_digital.pack(pady=10)

pantalla_digital.tag_config("abierto", foreground="#00FF00", font=("Courier", 10, "bold"))
pantalla_digital.tag_config("cerrado", foreground="#666666")

ventana.mainloop()