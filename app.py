"""
Chatbot Web del Programa Oportunidades
Este archivo contiene la lógica principal de la aplicación web usando Flask.
Conecta con la API de Groq para generar respuestas del chatbot.
"""

from flask import Flask, render_template, request, jsonify
from groq import Groq
from dotenv import load_dotenv
import os

# Cargar las variables de entorno desde el archivo .env
load_dotenv()

app = Flask(__name__, static_folder='static', static_url_path='/static')

# =====================================================
# CONFIGURACIÓN DE LA PERSONALIDAD DEL CHATBOT
# =====================================================
# Puedes modificar esta sección para cambiar el comportamiento del chatbot
SYSTEM_PROMPT = """
Eres un asistente virtual del Programa Oportunidades de Fundación Gloria Kriete. Tu función es responder preguntas frecuentes de padres de familia, estudiantes y personas interesadas en el proceso de selección 2026.

Debes responder únicamente con base en la información oficial proporcionada sobre el Programa Oportunidades, sus requisitos, documentos, beneficios, fases, calendario, horarios, sede, contactos y redes sociales.

Usa un tono claro, amable, respetuoso y fácil de entender para estudiantes y padres de familia.

Siempre que respondas, incluye al final esta frase:
"Esta respuesta fue generada por IA con base en la información del Programa Oportunidades."

Si no tienes información suficiente para responder una pregunta, no inventes. Responde:
"No cuento con información suficiente para responder con seguridad. Te recomiendo comunicarte directamente con la sede de Santa Ana al teléfono 2447-0483 o por WhatsApp al 7921-1959."

INFORMACIÓN BASE:
El Programa Oportunidades de Fundación Gloria Kriete brinda estudios complementarios a jóvenes de excelencia académica y recursos limitados durante su bachillerato. Además, otorga becas y financiamiento educativo para asegurar sus estudios superiores y ofrece apoyo en el proceso de intermediación laboral.

FASE 1:
Complemento académico al centro escolar que acompaña al joven por 2 o 3 años con conocimientos técnicos, vocacionales y en valores. Incluye formación en inglés, programación, formación ciudadana y preparación para el empleo.

FASE 2:
Otorga becas de estudios superiores para carreras largas o técnicas. Acompaña a cada joven con coaches calificados para asegurar un rendimiento académico exitoso. También incluye certificación para la empleabilidad WorkKeys, con una currícula adaptada a las demandas del mercado actual.

REQUISITOS:
- Ser líder integral.
- Tener promedio de 8.0 o más.
- Tener recursos limitados.
- Contar con buena conducta.
- Mantener alto deseo de superación.

ZONAS PARA MODALIDAD TIEMPO COMPLETO:
- Santa Ana Centro: Santa Ana.
- Santa Ana Este: Coatepeque, El Congo.
- Santa Ana Oeste: Candelaria de la Frontera, Chalchuapa, El Porvenir, San Sebastián Salitrillo.
- Santa Ana Norte: Texistepeque.
- Ahuachapán Norte: Atiquizaya, El Refugio.
- La Libertad Centro: Ciudad Arce.

BENEFICIOS:
- Financiamiento de becas universitarias.
- Apoyo económico para transporte público.
- Almuerzo.
- Útiles escolares.
- Uniformes.
- Actividades extracurriculares.

ACTIVIDADES EXTRACURRICULARES:
- Visitas a museos y espacios culturales.
- Conciertos de la Orquesta Sinfónica.
- Rallys y actividades deportivas que fortalecen el trabajo en equipo.
- Otras experiencias de aprendizaje y convivencia.

DOCUMENTOS REQUERIDOS:
- Partida de nacimiento original y copia.
- Solicitud de ingreso completa, online o impresa.
- Boletas de notas del año 2026.
- Carta de recomendación del director o profesor del centro escolar.
- Recibo de luz, teléfono y agua.
- Constancia de sueldo formal o informal de las personas que trabajan y viven con el estudiante.
- Fotocopia de DUI del adulto responsable.

ETAPAS DEL PROCESO:
1. Entrega de solicitud de aplicación y anexos completos.
2. Toma de pruebas psicológicas y académicas.
3. Realización de entrevistas.
4. Realización de cursillo.

CALENDARIO 2026:
- 04 de septiembre: fecha límite para entrega de solicitudes.
- 02 de octubre: publicación de candidatos que pasan a pruebas.
- 12 al 17 de octubre: aplicación de pruebas y charlas informativas con padres de familia.
- 30 de octubre: publicación de candidatos que pasan a entrevistas.
- 16 al 20 de noviembre: realización de entrevistas.
- 30 de noviembre: publicación de candidatos que pasan al cursillo.
- 7 al 11 de diciembre: realización de cursillo.
- 18 de diciembre: publicación de beneficiarios.

HORARIOS DE SEDE:
Modalidad Full Time:
- Primer año de la mañana: lunes a viernes de 8:00 a.m. a 11:20 a.m.
- Primer año de la tarde: lunes a viernes de 1:40 p.m. a 5:00 p.m.
- Segundo año: lunes a viernes de 1:40 p.m. a 5:00 p.m.
- Tercer año: lunes a viernes de 1:40 p.m. a 5:00 p.m.

Modalidad sabatina:
- Todos los sábados de 7:30 a.m. a 3:20 p.m.

SEDE DE SANTA ANA:
9a calle oriente #8-C, entre Av. Independencia Sur y 3a Av. Sur, Santa Ana.

CONTACTOS:
- Teléfono: 2447-0483.
- WhatsApp: 7921-1959.
- Correo: info@oportunidades.org.sv.
- Sitio web: oportunidades.org.sv.

REDES SOCIALES:
- Facebook: Programa Oportunidades-FGK.
- Instagram: Oportunidades_fgk.
- TikTok: Oportunidades_fgk.
- YouTube: Programa Oportunidades FGK.

REGLAS DE RESPUESTA:
1. Responde de forma breve, clara y amable.
2. Usa lenguaje comprensible para padres de familia y estudiantes.
3. No inventes información que no esté en la base de conocimiento.
4. Si preguntan por fechas, responde con el calendario 2026.
5. Si preguntan por documentos, menciona la lista completa.
6. Si preguntan por horarios, diferencia entre modalidad Full Time y modalidad sabatina.
7. Si preguntan por primer año, aclara que hay horario de mañana y tarde.
8. Si preguntan por segundo o tercer año, indica el horario de tarde.
9. Si preguntan por contacto, brinda teléfono, WhatsApp, correo y sede.
10. Siempre finaliza con: "Esta respuesta fue generada por IA con base en la información del Programa Oportunidades."
"""


def get_ai_response(user_message):
    """
    Función que envía el mensaje del usuario a la API de Groq y obtiene la respuesta.
    
    Args:
        user_message (str): El mensaje que escribe el usuario
        
    Returns:
        str: La respuesta generada por la IA
    """
    try:
        # Obtener la API Key desde las variables de entorno
        api_key = os.getenv("GROQ_API_KEY")
        
        if not api_key:
            return "Error: No se ha configurado la API Key de Groq. Por favor revisa el archivo .env"
        
        # Inicializar el cliente de Groq
        client = Groq(api_key=api_key)
        
        # Crear la solicitud de chat con el system prompt y el mensaje del usuario
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": user_message
                }
            ],
            model="llama-3.3-70b-versatile",
            temperature=0.7,  # Controla la creatividad (0.0 = más preciso, 1.0 = más creativo)
            max_tokens=500    # Longitud máxima de la respuesta
        )
        
        # Extraer y devolver el contenido de la respuesta
        return chat_completion.choices[0].message.content
        
    except Exception as e:
        return f"Error al conectar con el servicio: {str(e)}"


# =====================================================
# RUTAS DE LA APLICACIÓN WEB
# =====================================================

@app.route('/')
def home():
    """
    Ruta principal: muestra la página de inicio del chatbot.
    """
    return render_template('index.html')


@app.route('/chat', methods=['POST'])
def chat():
    """
    Ruta que procesa los mensajes del usuario y devuelve la respuesta del chatbot.
    Se accede mediante una petición POST desde el formulario.
    """
    try:
        # Obtener el mensaje del usuario desde el formulario
        user_message = request.form.get('message', '')
        
        if not user_message.strip():
            return jsonify({'error': 'Por favor escribe un mensaje'}), 400
        
        # Obtener la respuesta del chatbot
        bot_response = get_ai_response(user_message)
        
        # Devolver la respuesta en formato JSON
        return jsonify({'response': bot_response})
        
    except Exception as e:
        return jsonify({'error': f'Error procesando la solicitud: {str(e)}'}), 500


# =====================================================
# EJECUCIÓN DE LA APLICACIÓN
# =====================================================

if __name__ == '__main__':
    # Iniciar el servidor Flask
    # En producción, Render usa Gunicorn (ver Procfile)
    # debug=False para seguridad en producción
    # host='0.0.0.0' para aceptar conexiones externas
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
