# 🏷️ Feria del Usado - Registro de Ventas

Aplicación web simple para registrar ventas en una feria del usado.
Funciona en el navegador del celular, sin internet.

---

## 📁 Estructura de archivos

```
feria_ventas/
│
├── app.py              ← Backend (servidor Python)
├── requirements.txt    ← Lista de dependencias
├── ventas.db           ← Base de datos (se crea sola al ejecutar)
│
└── templates/
    └── index.html      ← Interfaz web (todo en una página)
```

---

## 🚀 Instrucciones para ejecutar en VS Code

### Paso 1 – Tener Python instalado
Abrí una terminal y verificá con:
```
python --version
```
Necesitás Python 3.8 o superior. Si no lo tenés, descargalo de https://python.org

---

### Paso 2 – Abrir la carpeta en VS Code
1. Abrí VS Code
2. Archivo → Abrir Carpeta → seleccioná la carpeta `feria_ventas`

---

### Paso 3 – Abrir la terminal integrada
En VS Code: menú Terminal → Nueva Terminal (o `Ctrl + ñ`)

---

### Paso 4 – Instalar Flask (solo la primera vez)
```
pip install flask
```
O usando el archivo de dependencias:
```
pip install -r requirements.txt
```

---

### Paso 5 – Ejecutar la aplicación
```
python app.py
```
Vas a ver algo así:
```
==================================================
  Feria del Usado - Registro de Ventas
  Abrí en el navegador: http://localhost:5000
  Desde el celular (misma red WiFi):
  Buscá tu IP con 'ipconfig' y abrí http://<TU_IP>:5000
==================================================
```

---

### Paso 6 – Abrir en el navegador
- **En la PC:** abrí http://localhost:5000
- **En el celular:** la PC y el celular tienen que estar en la misma red WiFi.
  1. En la terminal de Windows, ejecutá `ipconfig`
  2. Buscá "Dirección IPv4" (ejemplo: 192.168.1.105)
  3. En el celular, abrí el navegador y entrá a http://192.168.1.105:5000

---

### Para detener la aplicación
Presioná `Ctrl + C` en la terminal.

---

## 💾 ¿Dónde se guardan los datos?

En el archivo `ventas.db` que se crea automáticamente en la carpeta del proyecto.
Este archivo contiene toda la base de datos SQLite con tus ventas.

**¡No lo borrés si querés conservar el historial!**

---

## 🔧 Posibles problemas

| Problema | Solución |
|----------|----------|
| `ModuleNotFoundError: flask` | Ejecutá `pip install flask` |
| "No se puede conectar" desde el celular | Verificá que ambos dispositivos estén en la misma red WiFi |
| Puerto 5000 en uso | Cambiá el puerto en `app.py`: `app.run(port=5001)` |
