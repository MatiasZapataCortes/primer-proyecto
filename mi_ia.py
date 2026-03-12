import random
import tkinter as tk
import datetime

historial = ""
mensaje = ""
respuesta = ""
nombre_usuario = ""
conocimiento = {}
hora = datetime.datetime.now().strftime("[%H:%M]")
fecha = datetime.datetime.now().strftime("%D")
# cargar conocimiento desde archivo
try:
    with open("conocimiento.txt", "r") as archivo:
        for linea in archivo:
            palabra, significado = linea.strip().split("=")
            conocimiento[palabra] = significado
    
        
            
except:
    pass

#Funcion responder-------------------------------
def responder():
    global nombre_usuario
    mensaje = entrada.get().lower()
    chat.insert(tk.END, hora + "Tu: " + mensaje + "\n")
    respuesta = ""

    if mensaje.startswith("aprende "):

        partes = mensaje.replace("aprende ", "").split("=")

        if len(partes) == 2:
            palabra = partes[0].strip()
            significado = partes[1].strip()

            conocimiento[palabra] = significado

            # guardar en archivo
            with open("conocimiento.txt", "a") as archivo:
                archivo.write(palabra + "=" + significado + "\n")

            respuesta = "aprendido"
        else:
            respuesta ="Bot: Usa este formato: aprende palabra = significado"

#Revisa si hay algun "conocimiento" guardado en el txt
    
    elif any(palabra in mensaje for palabra in conocimiento):
        for palabra in conocimiento:
            if palabra in mensaje: 
                respuesta = conocimiento[palabra]
               
                    
                break
        
#Respuestas--------------------------------------------------------------
    elif "hola" in mensaje or "buenas" in mensaje:
        respuestas = ["hola!, como te encuentras?", "buenas,  ¿como va todo?", "Hola, ¿como estas?", "hey"]
        respuesta = random.choice(respuestas)

    elif "hora" in mensaje:
        respuesta = hora
    elif "como estas" in mensaje:
        respuestas = ["muy bien, gracias!", "super bien, gracias y tu ¿como estas?", "super bien, gracias!"]
        respuesta = random.choice(respuestas)

    elif "mi nombre es" in mensaje:
        nombre_usuario = mensaje.replace("mi nombre es ", "")
        respuestas = ["un placer ", "mucho gusto ", "un placer conocerte "]
        respuesta = random.choice(respuestas) + nombre_usuario

    elif "me llamo" in mensaje:
        nombre_usuario = mensaje.replace("me llamo ", "")
        respuestas = ["un placer ", "mucho gusto ", "un placer conocerte "]
        respuesta = random.choice(respuestas) + nombre_usuario

    elif "me llamaba" in mensaje or "sabes mi nombre" in mensaje or "te acuerdas como me llamaba" in mensaje:
        if nombre_usuario != "":
            respuesta = nombre_usuario
        else:
            respuesta = "Aún no me has dicho tu nombre"

    elif "tu nombre" in mensaje or "te llamas" in mensaje:
        respuesta ="Mini IA"

    elif "bien" in mensaje:
        respuestas = ["Me alegra escuchar eso", "¡Genial!", "Qué bueno!", "Perfecto!"]
        respuesta = random.choice(respuestas)

    elif "mal" in mensaje:
        respuestas = ["Espero que tu día mejore", "Ánimo ", "Mañana será mejor", "Todo va a mejorar"]
        respuesta = random.choice(respuestas)

    elif "gracias" in mensaje:
        respuestas = ["No hay de que", "¡De nada!", "Cuando quieras ^^"]
        respuesta = random.choice(respuestas)

    elif "adios" in mensaje:
        respuestas = ["Nos vemos!", "¡Hasta luego!"]
        respuesta = random.choice(respuestas)

#COMANDOS ---------------------
    elif mensaje == "/limpiar":
        chat.delete("1.0", tk.END)
        respuesta = "Chat limpiado"
    
    elif mensaje == "/fecha":
        respuesta = fecha
    
    elif mensaje == "/ayuda":
        respuesta ="Intenta hablarle o prueba con Comandos: /limpiar /fecha"
    
    elif mensaje == "/numero":
        respuesta = "Tu numero es " + str(random.randint(1,10))
    
    elif mensaje == "/aprendido": 
        if conocimiento:
            respuesta = "Esto es lo que se:\n"
            
            for palabra, significado in conocimiento.items():
                respuesta += palabra + "=" + significado + "\n"
        else:
            respuesta = "Aun no he aprendido nada"
        

        


        
#-------------------------------
    else:
        respuesta = "No entiendo eso"

    chat.insert(tk.END, hora + "Bot: " + respuesta + "\n\n")
    with open ("historial.txt", "a") as archivo:
        archivo.write("[" + hora + "]Tu: " + mensaje + "\n")
        archivo.write("[" + hora + "]Bot: " + respuesta + "\n")
    #hacer auto-scroll
    chat.see(tk.END)
    entrada.delete(0, tk.END)

ventana = tk.Tk()
ventana.title("Mini IA")

chat = tk.Text(ventana, height=20, width=50)
chat.pack()

entrada = tk.Entry(ventana, width=40)
entrada.pack()
def limpiar (): chat.delete("1.0", tk.END)


boton = tk.Button(ventana, text="Enviar", command=responder)
boton.pack()
boton = tk.Button(ventana, text="Limpiar", command= limpiar)
boton.pack()

ventana.bind("<Return>", lambda event: responder())

ventana.mainloop()