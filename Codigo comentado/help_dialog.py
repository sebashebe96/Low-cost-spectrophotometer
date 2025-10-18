# -*- coding: utf-8 -*-
"""
Define la clase 'HelpDialog', que crea la ventana de ayuda de la aplicación.

Muestra una ventana con un árbol de temas navegable y el contenido del
tema seleccionado, facilitando la consulta de la documentación.
"""

from PyQt5.QtWidgets import (
    QVBoxLayout, QDialog, QDialogButtonBox, QTreeWidget,
    QTreeWidgetItem, QTextBrowser, QSplitter
)
from PyQt5.QtCore import Qt

class HelpDialog(QDialog):
    """Implementa la ventana de diálogo de ayuda."""
    def __init__(self, parent=None):
        """Inicializa la ventana, sus widgets y pobla el árbol de ayuda."""
        super().__init__(parent)
        self.setWindowTitle("Ayuda - Espectrofotómetro AS726X")
        self.setMinimumWidth(850) 
        self.setMinimumHeight(650)

        self.help_topics = self._create_help_topics()

        main_layout = QVBoxLayout(self)
        splitter = QSplitter(Qt.Horizontal)

        self.tree_widget = QTreeWidget()
        self.tree_widget.setHeaderLabel("Temas de Ayuda")
        self._populate_tree()
        self.tree_widget.currentItemChanged.connect(self._on_tree_item_changed)
        self.tree_widget.setMinimumWidth(300) 
        self.tree_widget.setMaximumWidth(450)

        self.text_browser = QTextBrowser()
        self.text_browser.setOpenExternalLinks(True)

        splitter.addWidget(self.tree_widget)
        splitter.addWidget(self.text_browser)
        splitter.setStretchFactor(1, 1) 

        main_layout.addWidget(splitter)

        button_box = QDialogButtonBox(QDialogButtonBox.Ok)
        button_box.accepted.connect(self.accept)
        main_layout.addWidget(button_box)

        first_item = self.tree_widget.topLevelItem(0)
        if first_item:
            self.tree_widget.setCurrentItem(first_item)
            
    def _create_help_topics(self):
        """Define y retorna el diccionario que contiene todo el texto de ayuda."""
        topics = {
            "Introducción": """
                <h2>1. Introducción</h2>
                <p>Esta aplicación permite controlar un espectrofotómetro basado en el sensor AS726X para realizar diversas mediciones espectrales. Esta guía detalla las funcionalidades y cómo utilizarlas.</p>
                <p>La interfaz se divide en un panel de control a la izquierda y un área de visualización principal a la derecha, organizada en pestañas.</p>
            """,
            "Panel de Control (Izquierda)": {
                "Conexión Serial": """
                    <h3>2.1. Conexión Serial</h3>
                    <p>Gestiona la comunicación con el espectrofotómetro.</p>
                    <ul>
                        <li><b>Puerto:</b> Selecciona el puerto COM al que está conectado el dispositivo.</li>
                        <li><b>Refrescar Puertos:</b> Actualiza la lista de puertos disponibles.</li>
                        <li><b>Conectar/Desconectar:</b> Inicia o termina la comunicación.</li>
                    </ul>
                """,
                "Control de Medición": """
                    <h3>2.2. Control y Configuración de Medición</h3>
                    <p>Configura y ejecuta los diferentes tipos de mediciones.</p>
                    <ul>
                        <li><b>Medir Referencia (I₀):</b> Mide el espectro del solvente o blanco. Este valor (I₀) es <strong>esencial</strong> para calcular Absorbancia/Transmitancia y para la sustracción de blanco. Coloque la cubeta con el blanco y presione este botón antes de medir muestras.</li>
                        <li><b>Tipo de Medición:</b>
                            <ul>
                                <li><b>Continuo:</b> Muestra espectros en tiempo real.</li>
                                <li><b>Único (Promediado):</b> Realiza 'M' lecturas y las promedia para obtener <u>un</u> espectro final que se guarda en la sesión.</li>
                                <li><b>Secuencial (Automático):</b> Realiza 'P' mediciones. Cada una es el promedio de 'M' sub-muestras. Los resultados se guardan automáticamente en un archivo CSV.</li>
                            </ul>
                        </li>
                        <li><b>Iniciar/Detener Medición:</b> Comienza o detiene el proceso según la configuración.</li>
                    </ul>
                """,
                "Gestión de Datos": """
                    <h3>2.3. Gestión de Datos</h3>
                    <p>Permite administrar los datos de la sesión actual.</p>
                    <ul>
                        <li><b>Guardar Datos Acumulados:</b> Guarda la referencia (I₀) y las mediciones (I) de la sesión (obtenidas en modo "Único") en un archivo CSV.</li>
                        <li><b>Guardar Selección Superpuesta:</b> Guarda únicamente los espectros seleccionados en la lista de superposición.</li>
                        <li><b>Limpiar Datos en Memoria:</b> Borra todos los datos de la sesión (I₀, I, curvas activas) de la memoria interna.</li>
                        <li><b>Exportar Gráfico:</b> Guarda una imagen del gráfico de la pestaña actualmente visible.</li>
                    </ul>
                """,
                "Cálculo de Concentración": """
                    <h3>2.4. Cálculo de Concentración</h3>
                    <p>Estima la concentración 'C' de una muestra. El método de cálculo depende de las opciones activadas:</p>
                    <ul>
                        <li><b>Requisito:</b> El tipo de gráfico en la pestaña "Espectro Principal" debe ser "Absorbancia".</li>
                        <li><b>Parámetros Base (Ley de Beer-Lambert):</b>
                            <ul>
                                <li><b>Coef. Absortividad Molar (ε) y Camino Óptico (b):</b> Se usan para el cálculo A = εbc si ninguna otra opción está activa.</li>
                            </ul>
                        </li>
                        <li><b>Longitud de Onda para Cálculo:</b> λ en la que se toma la absorbancia (A) para el cálculo.</li>
                        <li><b>Usar Curva de Sesión (A_custom vs C):</b> Calcula 'C' usando la curva de calibración creada en la pestaña "Calibración". Tiene prioridad sobre la Ley de Beer-Lambert.</li>
                        <li><b>Usar Ajuste con Modelo de Transferencia:</b> Este método convierte la absorbancia medida (A_custom) a una absorbancia ajustada (A_ajustada) usando un modelo de transferencia y luego calcula 'C' con una calibración de referencia. Requiere configuración previa en el panel de "Calibración de Referencia".</li>
                        <li><b>Calcular y Registrar Concentración:</b> Realiza el cálculo y guarda el espectro de absorbancia actual con una etiqueta que incluye la concentración resultante.</li>
                    </ul>
                """,
                "Calibración de Referencia": """
                    <h3>2.5. Configurar Calibración de Referencia</h3>
                    <p>Permite ingresar los parámetros de una curva de calibración obtenida con un equipo de referencia. Estos parámetros son <b>necesarios</b> para que funcione la opción "Usar Ajuste con Modelo de Transferencia".</p>
                     <ul>
                        <li><b>Tipo de Calibración:</b> Permite definir la calibración de referencia como una curva lineal (A_ref = mC + b) o un factor (A_ref = (εL)C).</li>
                        <li><b>Guardar Parámetros:</b> Almacena los valores ingresados para la longitud de onda seleccionada.</li>
                    </ul>
                """
            },
            "Pestañas de Visualización": {
                 "Pestaña: Espectro Principal": """
                    <h3>3.1. Espectro Principal</h3>
                    <p>Muestra gráficamente los datos espectrales. Incluye una barra de herramientas para zoom, paneo y guardado de imagen.</p>
                    <h4>Tipo de Gráfico:</h4>
                    <ul>
                        <li><b>Intensidad:</b> Muestra los valores de intensidad lumínica (I).</li>
                        <li><b>Absorbancia:</b> Muestra A = -log₁₀(I / I₀). Requiere una medición de referencia (I₀) previa.</li>
                        <li><b>Transmitancia (%T):</b> Muestra (I/I₀)×100. Requiere I₀.</li>
                    </ul>
                    <h4>Personalización del Gráfico:</h4>
                    <ul>
                        <li><b>Superponer mediciones guardadas:</b> Permite visualizar múltiples mediciones de la sesión actual juntas.</li>
                        <li><b>Opciones adicionales:</b> Permite usar escala logarítmica, mostrar marcadores en los puntos y visualizar la referencia I₀ en el modo de intensidad.</li>
                    </ul>
                """,
                "Pestaña: Curva Conc. vs Medición": """
                    <h3>3.2. Curva Conc. vs Medición</h3>
                    <p>Permite construir un gráfico genérico de una variable X (ej. Concentración, Tiempo) contra un valor Y medido directamente (Intensidad, Absorbancia, etc.) para una longitud de onda específica.</p>
                    <h4>Flujo de trabajo:</h4>
                    <ol>
                        <li>Seleccione el tipo de valor Y y la longitud de onda.</li>
                        <li>Ingrese el valor correspondiente para el eje X.</li>
                        <li>Presione "Medir Valor Y Directamente".</li>
                        <li>Una vez obtenido el valor Y, presione "Añadir Punto a la Curva".</li>
                    </ol>
                """,
                "Pestaña: Calibración y Transferencia": """
                    <h3>3.3. Calibración y Transferencia</h3>
                    <p>Esta pestaña permite crear curvas de calibración y modelos de transferencia. Un selector en la parte superior permite elegir qué gráfico visualizar.</p>
                    <h4>Gráfico: Calibración (A_custom vs C)</h4>
                    <p>Permite crear una curva de calibración de sesión usando soluciones de concentración conocida.</p>
                    <ol>
                        <li>Mida I₀ en el panel de control principal.</li>
                        <li>Para cada estándar: ingrese su concentración, mida su absorbancia (A_custom) y añada el punto.</li>
                        <li>Una vez tenga suficientes puntos, presione "Aplicar Curva(s)" para que pueda ser usada en el panel de "Cálculo de Concentración".</li>
                    </ol>
                    <h4>Gráfico: Transferencia (A_ref vs A_custom)</h4>
                    <p>Permite crear un modelo matemático para correlacionar las mediciones de este equipo (A_custom) con las de un equipo de referencia (A_ref).</p>
                    <ol>
                        <li>Al añadir puntos de calibración, ingrese también el valor de absorbancia medido en el equipo de referencia (A_ref).</li>
                        <li>El sistema ajustará una recta a los puntos (A_custom, A_ref).</li>
                        <li>Presione "Aplicar Curva(s)" para enviar este modelo a la aplicación principal.</li>
                    </ol>
                """
            },
            "Soporte y Créditos": """
                <h3>4. Soporte y Créditos</h3>
                <hr>
                <p>Para soporte, reporte de errores o sugerencias, por favor contacte al desarrollador.</p>
                <ul>
                    <li><b>Desarrollador:</b> Sebastian Herrera Betancur</li>
                    <li><b>Correo:</b> <a href="mailto:s.herrerab@uniandes.edu.co">s.herrerab@uniandes.edu.co</a></li>
                    <li><b>Grupo de Investigación:</b> Biomicrosystems (<a href="https://github.com/Biomicrosystems">GitHub</a>)</li>
                </ul>
                <p>Al reportar un error, es útil incluir los pasos para reproducirlo y, si es posible, exportar el "Log de Comunicación" desde el menú Archivo.</p>
            """
        }
        return topics

    def _populate_tree(self, parent_item=None, dictionary=None):
        """Llena el QTreeWidget recursivamente a partir del diccionario de temas."""
        if dictionary is None:
            dictionary = self.help_topics
        if parent_item is None:
            parent_widget = self.tree_widget
        else:
            parent_widget = parent_item

        for key, value in dictionary.items():
            item = QTreeWidgetItem(parent_widget, [key])
            if isinstance(value, dict):
                # Es una categoría, llamada recursiva
                self._populate_tree(item, value)
            else:
                # Es un tema, guarda el contenido HTML
                item.setData(0, Qt.UserRole, value) 

            if parent_item is None: 
                item.setExpanded(True)


    def _on_tree_item_changed(self, current_item, previous_item):
        """Se activa al seleccionar un nuevo tema para mostrar su contenido."""
        if current_item:
            self._display_topic(current_item)

    def _display_topic(self, item):
        """Muestra el contenido HTML del tema seleccionado en el QTextBrowser."""
        html_content = item.data(0, Qt.UserRole) 
        if html_content:
            self.text_browser.setHtml(f"<html><body>{html_content}</body></html>")
        else:
            default_text = f"<h2>{item.text(0)}</h2><p>Seleccione un subtema específico de la lista para ver su contenido detallado.</p>"
            if item.childCount() > 0:
                first_child = item.child(0)
                self.tree_widget.setCurrentItem(first_child) 
                return 
            self.text_browser.setHtml(f"<html><body>{default_text}</body></html>")