# 🎓 Chatbot Web - Programa Oportunidades

Chatbot web desarrollado con Flask y Python que utiliza la API de Groq para responder preguntas de estudiantes y padres de familia sobre el Programa Oportunidades.

---

## 1. Explicación General del Proyecto

Este proyecto transforma un chatbot de consola básico en una aplicación web moderna y funcional. El chatbot:

- **Funciona como asistente virtual** del Programa Oportunidades
- **Responde preguntas** sobre horarios, actividades, evaluaciones, plataformas y más
- **Tiene una interfaz web amigable** diseñada para estudiantes y padres
- **Usa inteligencia artificial** a través de la API de Groq con el modelo Qwen
- **Es seguro** porque la API Key se guarda en variables de entorno, no en el código

El proyecto está diseñado para ser **simple de entender y modificar**, ideal para quienes están aprendiendo desarrollo web con Python.

---

## 2. Estructura de Carpetas

```
Windsurf/
│
├── app.py                 # Archivo principal con la lógica de Flask y el chatbot
├── requirements.txt       # Lista de librerías Python necesarias
├── .env.example          # Plantilla para configurar la API Key
├── .env                  # Archivo con tu API Key real (debes crearlo)
├── README.md             # Este archivo con instrucciones
│
├── templates/            # Carpeta con archivos HTML
│   └── index.html       # Página principal del chatbot
│
└── static/              # Carpeta con archivos estáticos
    └── style.css        # Estilos CSS para el diseño
```

---

## 3. Código Completo de Cada Archivo

### 📄 `app.py`
**¿Qué hace?** Es el cerebro de la aplicación. Contiene:
- La configuración de Flask (framework web)
- La función que conecta con la API de Groq
- Las rutas web (página de inicio y procesamiento de mensajes)
- La personalidad del chatbot (system prompt)

**Sección importante para personalizar:** Busca la variable `SYSTEM_PROMPT` para modificar cómo responde el chatbot.

---

### 📄 `templates/index.html`
**¿Qué hace?** Es la interfaz visual que ve el usuario. Contiene:
- Estructura HTML de la página
- El diseño del chat (mensajes, input, botón)
- Código JavaScript para enviar mensajes al servidor
- Animaciones y efectos visuales

---

### 📄 `static/style.css`
**¿Qué hace?** Define el aspecto visual del chatbot. Incluye:
- Colores y tipografía moderna
- Diseño responsive (se adapta a móviles y computadoras)
- Animaciones suaves
- Estilos para mensajes del usuario y del bot

---

### 📄 `requirements.txt`
**¿Qué hace?** Lista las librerías Python que necesitan instalarse:
- `flask`: Framework web para crear la aplicación
- `groq`: Librería para conectar con la API de Groq
- `python-dotenv`: Para manejar variables de entorno de forma segura

---

### 📄 `.env.example`
**¿Qué hace?** Es una plantilla que muestra cómo debe verse el archivo `.env`. Debes copiarlo y renombrarlo a `.env`, luego poner tu API Key real.

---

## 4. Archivo `requirements.txt`

```
flask==3.0.0
groq==0.5.0
python-dotenv==1.0.0
```

---

## 5. Pasos para Instalar y Ejecutar (Windows con VS Code)

### Paso 1: Abrir el proyecto en Visual Studio Code
1. Abre Visual Studio Code
2. Ve a `File` > `Open Folder`
3. Selecciona la carpeta `Windsurf` del proyecto

### Paso 2: Crear un entorno virtual (recomendado)
Abre la terminal en VS Code (`Ctrl + ñ` o `Terminal > New Terminal`) y ejecuta:

```powershell
python -m venv venv
```

### Paso 3: Activar el entorno virtual
```powershell
venv\Scripts\activate
```
*Verás que aparece `(venv)` al inicio de la línea de comandos*

### Paso 4: Instalar las librerías necesarias
```powershell
pip install -r requirements.txt
```

### Paso 5: Configurar la API Key (ver sección 6 abajo)

### Paso 6: Ejecutar la aplicación
```powershell
python app.py
```

Verás un mensaje como:
```
 * Running on http://127.0.0.1:5000
```

### Paso 7: Abrir el chatbot en tu navegador
1. Abre tu navegador web (Chrome, Edge, Firefox)
2. Ve a: `http://127.0.0.1:5000`
3. ¡Listo! Ya puedes usar el chatbot

---

## 6. Cómo Configurar la API Key

### ¿Qué es una API Key?
Es una clave secreta que te da Groq para usar su servicio de inteligencia artificial. **Nunca debes compartirla ni subirla a internet.**

### Pasos para obtener tu API Key:
1. Ve a [https://console.groq.com/](https://console.groq.com/)
2. Regístrate o inicia sesión
3. Ve a la sección de API Keys
4. Crea una nueva API Key
5. Copia la clave (algo como: `gsk_...`)

### Configurar la API Key en el proyecto:
1. En la carpeta del proyecto, copia el archivo `.env.example`
2. Renombra la copia a `.env` (sin el .example)
3. Abre el archivo `.env` con VS Code
4. Reemplaza `TU_API_KEY_AQUI` con tu clave real:
   ```
   GROQ_API_KEY=gsk_tu_clave_real_aqui
   ```
5. Guarda el archivo

### ⚠️ Recomendaciones de Seguridad:
- **NUNCA** compartas tu archivo `.env` con nadie
- **NUNCA** subas el archivo `.env` a GitHub o repositorios públicos
- El archivo `.env` ya está en `.gitignore` para evitar que se suba accidentalmente
- Si alguien obtiene tu API Key, puede usar tu cuenta y consumir tu crédito

---

## 7. Cómo Personalizar las Instrucciones del Chatbot

El comportamiento del chatbot se controla desde la variable `SYSTEM_PROMPT` en el archivo `app.py` (líneas 18-50).

### Para modificar la personalidad:

1. Abre `app.py` en VS Code
2. Busca la sección que dice:
   ```python
   # =====================================================
   # CONFIGURACIÓN DE LA PERSONALIDAD DEL CHATBOT
   # =====================================================
   ```
3. Modifica el texto dentro de las comillas triples `"""` 

### Ejemplos de personalizaciones:

**Para hacerlo más formal:**
```python
SYSTEM_PROMPT = """
Eres un asistente institucional formal del Programa Oportunidades.
Usa lenguaje académico y respeta los protocolos institucionales.
...
"""
```

**Para hacerlo más cercano:**
```python
SYSTEM_PROMPT = """
Eres un amigo del Programa Oportunidades que ayuda a estudiantes.
Usa lenguaje cercano, emojis y un tono amigable.
...
"""
```

**Para cambiar los temas permitidos:**
Modifica la sección "TEMAS SOBRE LOS QUE PUEDES AYUDAR" agregando o quitando temas.

---

## 8. Posibles Mejoras Futuras

Cuando domines esta versión básica, puedes considerar:

### Mejoras de Funcionalidad:
- **Historial de conversaciones:** Guardar las conversaciones en un archivo
- **Base de datos:** Usar SQLite para guardar preguntas frecuentes
- **Múltiples idiomas:** Agregar soporte para inglés y otros idiomas
- **Archivos adjuntos:** Permitir que los usuarios suban archivos
- **Voz a texto:** Integrar reconocimiento de voz

### Mejoras de Diseño:
- **Modo oscuro:** Agregar un botón para cambiar entre tema claro y oscuro
- **Avatares:** Agregar imágenes para el usuario y el bot
- **Emojis en respuestas:** Que el bot use emojis según el contexto
- **Animaciones más elaboradas:** Efectos más avanzados al enviar mensajes

### Mejoras Técnicas:
- **Despliegue en la nube:** Subir a Heroku, Render o similar
- **Autenticación:** Agregar login para usuarios
- **Rate limiting:** Limitar cuántas preguntas puede hacer un usuario
- **Caché:** Guardar respuestas frecuentes para ser más rápido

---

## 🎯 Características Actuales del Chatbot

El chatbot está configurado para:
- ✅ Responder con lenguaje claro, amable y respetuoso
- ✅ Dar respuestas breves pero útiles
- ✅ Orientar a estudiantes y padres de familia
- ✅ NO inventar información si no la conoce
- ✅ Responder sobre horarios, actividades, clases, asistencia, etc.
- ✅ NO dar información privada de estudiantes
- ✅ Mantener un tono institucional, cercano y educativo

---

## 🆘 Solución de Problemas Comunes

### Error: "No se ha configurado la API Key"
- **Solución:** Verifica que hayas creado el archivo `.env` y que la API Key esté correcta.

### Error: "ModuleNotFoundError"
- **Solución:** Asegúrate de haber instalado las librerías con `pip install -r requirements.txt`

### El chatbot no responde
- **Solución:** Verifica tu conexión a internet y que la API Key sea válida.

### La página no se carga
- **Solución:** Asegúrate de que el servidor esté corriendo (`python app.py`) y de visitar `http://127.0.0.1:5000`

---

## 📚 Recursos de Aprendizaje

- [Documentación de Flask](https://flask.palletsprojects.com/)
- [Documentación de Groq](https://console.groq.com/docs)
- [Tutorial de Python para principiantes](https://docs.python.org/es/3/tutorial/)

---

**¡Disfruta tu chatbot del Programa Oportunidades! 🎓**
