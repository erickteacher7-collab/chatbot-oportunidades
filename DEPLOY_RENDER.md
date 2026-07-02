# 🚀 Guía de Despliegue en Render (Host Gratuito)

Esta guía te explica cómo desplegar tu chatbot del Programa Oportunidades en **Render**, un servicio de hosting gratuito para aplicaciones web.

---

## ¿Qué es Render?

Render es una plataforma en la nube que ofrece hosting gratuito para aplicaciones web, bases de datos y servicios estáticos. Es ideal para proyectos como este chatbot.

---

## Paso 1: Preparar el Repositorio en GitHub

### 1.1 Crear cuenta en GitHub
Si no tienes cuenta, ve a [https://github.com/](https://github.com/) y regístrate.

### 1.2 Crear un nuevo repositorio
1. Inicia sesión en GitHub
2. Haz clic en el botón **+** (arriba a la derecha)
3. Selecciona **New repository**
4. Ponle un nombre, por ejemplo: `chatbot-oportunidades`
5. Marca **Public** (o Private si prefieres)
6. Haz clic en **Create repository**

### 1.3 Subir tu código a GitHub

Abre una terminal en VS Code en tu carpeta del proyecto y ejecuta estos comandos:

```powershell
# Inicializar git
git init

# Agregar todos los archivos
git add .

# Hacer el primer commit
git commit -m "Primer commit: Chatbot Programa Oportunidades"

# Agregar el repositorio remoto (reemplaza TU_USUARIO con tu nombre de usuario de GitHub)
git remote add origin https://github.com/TU_USUARIO/chatbot-oportunidades.git

# Subir el código
git branch -M main
git push -u origin main
```

**IMPORTANTE:** Antes de subir, asegúrate de que el archivo `.env` NO esté en el repositorio (ya está en `.gitignore`).

---

## Paso 2: Crear Cuenta en Render

1. Ve a [https://render.com/](https://render.com/)
2. Haz clic en **Sign Up**
3. Regístrate usando tu cuenta de **GitHub** (es la opción más fácil)
4. Verifica tu correo electrónico

---

## Paso 3: Conectar Render con GitHub

### 3.1 Autorizar Render
1. Después de registrarte, Render te pedirá permiso para acceder a tu GitHub
2. Haz clic en **Authorize render** para permitir el acceso

### 3.2 Crear nuevo Web Service
1. En el dashboard de Render, haz clic en **+ New** (arriba a la derecha)
2. Selecciona **Web Service**

---

## Paso 4: Configurar el Web Service

### 4.1 Conectar el repositorio
1. En la sección **Connect Repository**, busca tu repositorio `chatbot-oportunidades`
2. Haz clic en **Connect**

### 4.2 Configurar los detalles

**Name:** `chatbot-oportunidades` (o el nombre que prefieras)

**Region:** Selecciona la región más cercana a El Salvador (por ejemplo: **Oregon (US West)**)

**Branch:** `main`

**Runtime:** `Python 3`

**Build Command:** (deja vacío, Render detectará automáticamente)

**Start Command:** (deja vacío, Render usará el Procfile)

### 4.3 Configurar Variables de Entorno

1. Baja hasta la sección **Environment Variables**
2. Haz clic en **Add Environment Variable**
3. Agrega las siguientes variables:

**Variable 1:**
- **Key:** `GROQ_API_KEY`
- **Value:** Tu API Key de Groq (obtenla desde https://console.groq.com/)
- **Visibility:** Not Visible (para mantenerla segura)

4. Haz clic en **Add Environment Variable** para agregar más variables si es necesario

### 4.4 Plan Gratuito
1. En la sección **Instance Type**, selecciona **Free**
2. Verifica que aparezca: **Free - $0/month**

### 4.5 Crear el Web Service
1. Revisa toda la configuración
2. Haz clic en **Create Web Service**

---

## Paso 5: Esperar el Despliegue

1. Render comenzará a desplegar tu aplicación
2. Este proceso puede tardar **3-5 minutos** la primera vez
3. Verás el progreso en tiempo real:
   - Cloning repository
   - Installing dependencies
   - Building
   - Deploying

4. Cuando termine, verás un check verde ✅ y el estado **Live**

---

## Paso 6: Acceder a tu Chatbot

1. En la página de tu Web Service, verás la URL en la parte superior
2. Será algo como: `https://chatbot-oportunidades.onrender.com`
3. Haz clic en la URL para abrir tu chatbot
4. ¡Listo! Tu chatbot está ahora en línea y accesible desde cualquier lugar

---

## Paso 7: Actualizaciones Futuras

Cuando quieras hacer cambios en tu chatbot:

1. Haz los cambios en tu código local
2. Sube los cambios a GitHub:
   ```powershell
   git add .
   git commit -m "Descripción del cambio"
   git push
   ```
3. Render detectará automáticamente los cambios y redeployará tu aplicación

---

## 🔧 Solución de Problemas

### Error: "Build failed"
- Revisa los logs en Render para ver el error específico
- Verifica que `requirements.txt` tenga todas las dependencias
- Asegúrate de que el `Procfile` esté correcto

### Error: "Application error"
- Verifica que la variable de entorno `GROQ_API_KEY` esté configurada correctamente
- Revisa los logs para ver errores de conexión con Groq

### La aplicación no responde
- El plan gratuito de Render tiene "sleep mode" - la primera petición puede tardar 30-60 segundos en responder
- Después de la primera petición, responderá más rápido

### Error de conexión con Groq
- Verifica que tu API Key sea válida
- Asegúrate de tener crédito disponible en tu cuenta de Groq

---

## 💡 Consejos Importantes

### Seguridad
- **NUNCA** compartas tu API Key
- **NUNCA** subas el archivo `.env` a GitHub
- Render guarda las variables de entorno de forma segura

### Plan Gratuito de Render
- **Límites:**
  - 512 MB RAM
  - 0.1 CPU
  - La aplicación se "duerme" después de 15 minutos de inactividad
  - La primera petición después de "dormir" puede tardar hasta 60 segundos

- **Para uso personal o pequeño:** El plan gratuito es suficiente
- **Para uso intensivo:** Considera actualizar a un plan de pago

### Dominio Personalizado (Opcional)
Si quieres un dominio personalizado (ej: `chatbot.oportunidades.org.sv`):
1. En tu Web Service en Render, ve a **Settings**
2. Haz clic en **Domains**
3. Agrega tu dominio personalizado
4. Configura los DNS según las instrucciones de Render

---

## 📊 Monitoreo

En el dashboard de Render puedes:
- Ver los logs en tiempo real
- Monitorear el uso de recursos
- Ver métricas de rendimiento
- Configurar alertas

---

## 🎉 ¡Felicidades!

Tu chatbot del Programa Oportunidades ahora está en línea y accesible para estudiantes y padres de familia desde cualquier lugar con conexión a internet.

**URL de ejemplo:** `https://chatbot-oportunidades.onrender.com`

---

## 📞 Soporte

- **Documentación de Render:** [https://render.com/docs](https://render.com/docs)
- **Soporte de Render:** [https://render.com/support](https://render.com/support)
- **Comunidad de Render:** [https://community.render.com](https://community.render.com)
