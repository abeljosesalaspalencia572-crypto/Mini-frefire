from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label


class MiniFreeFire(App):
    # Variables globales del juego
    personaje = None
    vida_jugador = 0
    arma = None
    daño_arma = 0
    vida_enemigo = 140
    daño_enemigo = 25  # Daño fijo que te hace el enemigo

    def build(self):
        self.layout = BoxLayout(
            orientation="vertical",
            spacing=15,
            padding=30
        )

        # PANTALLA PRINCIPAL
        titulo = Label(text="🎮 MINI FREE FIRE", font_size=35, bold=True)
        jugar = Button(text="JUGAR", font_size=25, size_hint_y=0.15)
        jugar.bind(on_press=self.abrir_juego)
        config = Button(text="CONFIGURACIÓN", font_size=25, size_hint_y=0.15)
        config.bind(on_press=lambda x: self.mostrar_aviso("Aún no hay ajustes"))
        salir = Button(text="SALIR", font_size=25, size_hint_y=0.15)
        salir.bind(on_press=self.stop)

        self.layout.add_widget(titulo)
        self.layout.add_widget(jugar)
        self.layout.add_widget(config)
        self.layout.add_widget(salir)
        return self.layout

    def abrir_juego(self, instance):
        self.layout.clear_widgets()
        titulo = Label(text="🎮 ELIGE TU PERSONAJE", font_size=30, bold=True)

        soldado = Button(text="🪖 SOLDADO\n❤️ Vida: 230", font_size=22, size_hint_y=0.18)
        soldado.bind(on_press=lambda inst: self.guardar_personaje("Soldado", 230))
        francotirador = Button(text="🎯 FRANCOTIRADOR\n❤️ Vida: 180", font_size=22, size_hint_y=0.18)
        francotirador.bind(on_press=lambda inst: self.guardar_personaje("Francotirador", 180))
        medico = Button(text="🏥 MÉDICO\n❤️ Vida: 250", font_size=22, size_hint_y=0.18)
        medico.bind(on_press=lambda inst: self.guardar_personaje("Médico", 250))

        atras = Button(text="⬅️ VOLVER", font_size=20, size_hint_y=0.12)
        atras.bind(on_press=lambda x: self.build())

        self.layout.add_widget(titulo)
        self.layout.add_widget(soldado)
        self.layout.add_widget(francotirador)
        self.layout.add_widget(medico)
        self.layout.add_widget(atras)

    def guardar_personaje(self, nombre, vida):
        self.personaje = nombre
        self.vida_jugador = vida
        self.vida_enemigo = 140  # Reiniciamos vida del enemigo cada partida
        self.mostrar_armas()

    def mostrar_armas(self):
        self.layout.clear_widgets()
        titulo = Label(text="🔫 ELIGE TU ARMA", font_size=30, bold=True)

        escopeta = Button(text="🔫 Escopeta\n💥 Daño: 60", font_size=22, size_hint_y=0.18)
        escopeta.bind(on_press=lambda inst: self.ir_a_combate("Escopeta", 60))
        pistola = Button(text="🔫 Pistola\n💥 Daño: 30", font_size=22, size_hint_y=0.18)
        pistola.bind(on_press=lambda inst: self.ir_a_combate("Pistola", 30))
        rifle = Button(text="🔫 Rifle\n💥 Daño: 45", font_size=22, size_hint_y=0.18)
        rifle.bind(on_press=lambda inst: self.ir_a_combate("Rifle", 45))

        atras = Button(text="⬅️ CAMBIAR PERSONAJE", font_size=20, size_hint_y=0.12)
        atras.bind(on_press=lambda x: self.abrir_juego(None))

        self.layout.add_widget(titulo)
        self.layout.add_widget(escopeta)
        self.layout.add_widget(pistola)
        self.layout.add_widget(rifle)
        self.layout.add_widget(atras)

    def ir_a_combate(self, nombre_arma, daño):
        self.arma = nombre_arma
        self.daño_arma = daño
        self.mostrar_pantalla_combate()

    def mostrar_pantalla_combate(self):
        self.layout.clear_widgets()
        self.layout.spacing = 20
        self.layout.padding = 40

        # Título y datos de combate
        titulo = Label(text="⚔️ COMBATE", font_size=32, bold=True, size_hint_y=0.15)
        self.texto_estado = Label(
            text=f"👤 Tu vida: {self.vida_jugador} ❤️\n"
                 f"👾 Vida del enemigo: {self.vida_enemigo} ❤️\n\n"
                 f"🔫 Elegiste: {self.arma}\n"
                 f"💥 Tu daño: {self.daño_arma}",
            font_size=24,
            halign="center",
            size_hint_y=0.5
        )

        # Botón de atacar
        self.boton_atacar = Button(text="🔥 ATACAR", font_size=26, bold=True, size_hint_y=0.2)
        self.boton_atacar.bind(on_press=self.ciclo_ataque)

        # Botón de volver (solo aparece al final)
        self.boton_volver = Button(text="🏠 VOLVER AL MENÚ", font_size=22, size_hint_y=0.15)
        self.boton_volver.bind(on_press=lambda x: self.build())

        self.layout.add_widget(titulo)
        self.layout.add_widget(self.texto_estado)
        self.layout.add_widget(self.boton_atacar)

    # ✨ LÓGICA DEL CICLO DE COMBATE
    def ciclo_ataque(self, instance):
        # 1. Tu atacas primero
        self.vida_enemigo -= self.daño_arma
        if self.vida_enemigo <= 0:
            self.vida_enemigo = 0
            self.mostrar_resultado("¡GANASTE! 🎉\nDerrotaste al enemigo", "green")
            return

        # 2. El enemigo te ataca
        self.vida_jugador -= self.daño_enemigo
        if self.vida_jugador <= 0:
            self.vida_jugador = 0
            self.mostrar_resultado("PERDISTE... 💀\nEl enemigo te venció", "red")
            return

        # 3. Actualizamos la pantalla si nadie murió
        self.texto_estado.text = (
            f"👤 Tu vida: {self.vida_jugador} ❤️\n"
            f"👾 Vida del enemigo: {self.vida_enemigo} ❤️\n\n"
            f"🔫 Elegiste: {self.arma}\n"
            f"💥 Tu daño: {self.daño_arma}"
        )

    def mostrar_resultado(self, mensaje, color):
        self.layout.clear_widgets()
        resultado = Label(
            text=mensaje,
            font_size=32,
            bold=True,
            color=(0,1,0,1) if color == "green" else (1,0,0,1)
        )
        self.layout.add_widget(resultado)
        self.layout.add_widget(self.boton_volver)

    def mostrar_aviso(self, mensaje):
        self.layout.clear_widgets()
        aviso = Label(text=mensaje, font_size=28)
        volver = Button(text="ACEPTAR", font_size=22)
        volver.bind(on_press=lambda x: self.build())
        self.layout.add_widget(aviso)
        self.layout.add_widget(volver)


if __name__ == "__main__":
    MiniFreeFire().run()
