import customtkinter as ctk
import json
from logica.reservas import Reserva, GerenciadorReservas
from datetime import datetime


class App(ctk.CTk):

    def __init__(self):
        super().__init__()

        # ==========================================
        # CONFIGURAÇÃO
        # ==========================================

        self.title("LabBooking")
        self.geometry("1150x750")
        self.minsize(1050, 700)

        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")

        self.gerenciador = GerenciadorReservas()
        self.carregar_reservas()

        self.laboratorios = [
            "Lab 1",
            "Lab 2",
            "Lab 3"
        ]

        self.horarios_disponiveis = [
            ("08:00", "10:00"),
            ("10:00", "12:00"),
            ("13:00", "15:00"),
            ("15:00", "17:00")
        ]

        # ==========================================
        # CABEÇALHO
        # ==========================================

        self.header = ctk.CTkFrame(
            self,
            corner_radius=0
        )

        self.header.pack(
            fill="x"
        )

        # BOTÃO MODO ESCURO / CLARO

        self.botao_tema = ctk.CTkButton(
            self.header,
            text="🌙  Modo Escuro",
            width=160,
            height=35,
            corner_radius=10,
            command=self.alternar_tema
        )

        self.botao_tema.pack(
            side="right",
            padx=20,
            pady=15
        )

        self.titulo = ctk.CTkLabel(
            self.header,
            text="🧪 LabBooking",
            font=("Arial", 30, "bold")
        )

        self.titulo.pack(
            pady=(18, 2)
        )

        self.subtitulo = ctk.CTkLabel(
            self.header,
            text="Sistema de Reservas de Laboratórios",
            font=("Arial", 13)
        )

        self.subtitulo.pack(
            pady=(0, 18)
        )

        # ==========================================
        # CONTAINER PRINCIPAL
        # ==========================================

        self.container = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        self.container.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=30
        )

        self.mostrar_dashboard()

    # ==========================================
    # MODO ESCURO / MODO CLARO
    # ==========================================

    def alternar_tema(self):

        if ctk.get_appearance_mode() == "Dark":

            ctk.set_appearance_mode("Light")

            self.botao_tema.configure(
                text="🌙  Modo Escuro"
            )

        else:

            ctk.set_appearance_mode("Dark")

            self.botao_tema.configure(
                text="☀️  Modo Claro"
            )

    # ==========================================
    # FORMATAR DATA AUTOMATICAMENTE
    # ==========================================

    def formatar_data(self, event=None):

        entrada = event.widget

        texto = entrada.get()

        numeros = "".join(
            caractere
            for caractere in texto
            if caractere.isdigit()
        )

        numeros = numeros[:8]

        if len(numeros) <= 2:

            formatado = numeros

        elif len(numeros) <= 4:

            formatado = (
                numeros[:2]
                + "/"
                + numeros[2:]
            )

        else:

            formatado = (
                numeros[:2]
                + "/"
                + numeros[2:4]
                + "/"
                + numeros[4:]
            )

        entrada.delete(
            0,
            "end"
        )

        entrada.insert(
            0,
            formatado
        )
        
    # ==========================================
    # VALIDAR DATA REAL
    # ==========================================

    def data_valida(self, data):
        
        try:
            
            data_digitada = datetime.strptime(
                data,
                "%d/%m/%Y"
            ).date()

            if data_digitada < datetime.now().date():
                return False

            return True

        except ValueError:
            return False

    # ==========================================
    # SALVAR RESERVAS
    # ==========================================

    def salvar_reservas(self):

        dados = []

        for reserva in self.gerenciador.reservas:

            dados.append({
                "professor": reserva.professor,
                "laboratorio": reserva.laboratorio,
                "data": reserva.data,
                "horario_inicio": reserva.horario_inicio,
                "horario_fim": reserva.horario_fim
            })

        with open(
            "reservas.json",
            "w",
            encoding="utf-8"
        ) as arquivo:

            json.dump(
                dados,
                arquivo,
                ensure_ascii=False,
                indent=4
            )

    # ==========================================
    # CARREGAR RESERVAS
    # ==========================================

    def carregar_reservas(self):

        try:

            with open(
                "reservas.json",
                "r",
                encoding="utf-8"
            ) as arquivo:

                dados = json.load(arquivo)

            for item in dados:

                reserva = Reserva(
                    item["professor"],
                    item["laboratorio"],
                    item["data"],
                    item["horario_inicio"],
                    item["horario_fim"]
                )

                self.gerenciador.reservas.append(
                    reserva
                )

        except FileNotFoundError:

            # Primeira execução:
            # ainda não existe arquivo.
            pass

        except (
            json.JSONDecodeError,
            KeyError
        ):

            # Arquivo inválido ou incompleto.
            self.gerenciador.reservas = []

    # ==========================================
    # LIMPAR CONTAINER
    # ==========================================

    def limpar_container(self):

        for widget in self.container.winfo_children():
            widget.destroy()

    # ==========================================
    # DASHBOARD
    # ==========================================

    def mostrar_dashboard(self):

        self.limpar_container()

        # ======================================
        # BOAS-VINDAS
        # ======================================

        titulo = ctk.CTkLabel(
            self.container,
            text="Olá! 👋 Bem-vindo ao LabBooking",
            font=("Arial", 27, "bold")
        )

        titulo.pack(
            anchor="w",
            pady=(5, 3)
        )

        descricao = ctk.CTkLabel(
            self.container,
            text="Gerencie as reservas dos laboratórios de forma simples e rápida.",
            font=("Arial", 14)
        )

        descricao.pack(
            anchor="w",
            pady=(0, 25)
        )

        # ======================================
        # CARDS DE INFORMAÇÃO
        # ======================================

        frame_cards = ctk.CTkFrame(
            self.container,
            fg_color="transparent"
        )

        frame_cards.pack(
            fill="x"
        )

        # CARD RESERVAS

        card_reservas = ctk.CTkFrame(
            frame_cards,
            corner_radius=18
        )

        card_reservas.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 8)
        )

        ctk.CTkLabel(
            card_reservas,
            text="📋",
            font=("Arial", 30)
        ).pack(
            pady=(20, 0)
        )

        ctk.CTkLabel(
            card_reservas,
            text="Reservas",
            font=("Arial", 14, "bold")
        ).pack(
            pady=(5, 0)
        )

        self.label_total_reservas = ctk.CTkLabel(
            card_reservas,
            text=str(
                len(self.gerenciador.reservas)
            ),
            font=("Arial", 30, "bold")
        )

        self.label_total_reservas.pack(
            pady=(2, 20)
        )

        # CARD LABORATÓRIOS

        card_labs = ctk.CTkFrame(
            frame_cards,
            corner_radius=18
        )

        card_labs.pack(
            side="left",
            fill="both",
            expand=True,
            padx=8
        )

        ctk.CTkLabel(
            card_labs,
            text="🧪",
            font=("Arial", 30)
        ).pack(
            pady=(20, 0)
        )

        ctk.CTkLabel(
            card_labs,
            text="Laboratórios",
            font=("Arial", 14, "bold")
        ).pack(
            pady=(5, 0)
        )

        ctk.CTkLabel(
            card_labs,
            text="3",
            font=("Arial", 30, "bold")
        ).pack(
            pady=(2, 20)
        )

        # CARD DISPONIBILIDADE

        card_disponiveis = ctk.CTkFrame(
            frame_cards,
            corner_radius=18
        )

        card_disponiveis.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(8, 0)
        )

        ctk.CTkLabel(
            card_disponiveis,
            text="✅",
            font=("Arial", 30)
        ).pack(
            pady=(20, 0)
        )

        ctk.CTkLabel(
            card_disponiveis,
            text="Horários livres",
            font=("Arial", 14, "bold")
        ).pack(
            pady=(5, 0)
        )

        self.label_horarios_livres = ctk.CTkLabel(
            card_disponiveis,
            text="12",
            font=("Arial", 30, "bold")
        )

        self.label_horarios_livres.pack(
            pady=(2, 20)
        )

        # ======================================
        # BOTÕES
        # ======================================

        frame_botoes = ctk.CTkFrame(
            self.container,
            fg_color="transparent"
        )

        frame_botoes.pack(
            fill="x",
            pady=35
        )

        botao_nova = ctk.CTkButton(
            frame_botoes,
            text="📝  Nova Reserva",
            height=55,
            corner_radius=12,
            font=("Arial", 15, "bold"),
            command=self.mostrar_reservas
        )

        botao_nova.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 10)
        )

        botao_disponibilidade = ctk.CTkButton(
            frame_botoes,
            text="📅  Ver Disponibilidade",
            height=55,
            corner_radius=12,
            font=("Arial", 15, "bold"),
            command=self.abrir_disponibilidade
        )

        botao_disponibilidade.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(10, 0)
        )

        # ======================================
        # STATUS
        # ======================================

        status = ctk.CTkFrame(
            self.container,
            corner_radius=15
        )

        status.pack(
            fill="x",
            pady=10
        )

        ctk.CTkLabel(
            status,
            text="🟢  Sistema funcionando normalmente",
            font=("Arial", 14, "bold")
        ).pack(
            pady=18
        )

    # ==========================================
    # TELA DE RESERVAS
    # ==========================================

    def mostrar_reservas(self):

        self.limpar_container()

        # ======================================
        # CABEÇALHO DA TELA
        # ======================================

        frame_topo = ctk.CTkFrame(
            self.container,
            fg_color="transparent"
        )

        frame_topo.pack(
            fill="x",
            pady=(0, 15)
        )

        botao_voltar = ctk.CTkButton(
            frame_topo,
            text="← Voltar",
            width=100,
            command=self.mostrar_dashboard
        )

        botao_voltar.pack(
            side="left"
        )

        ctk.CTkLabel(
            frame_topo,
            text="📝 Nova Reserva",
            font=("Arial", 25, "bold")
        ).pack(
            side="left",
            padx=20
        )

        # ======================================
        # ÁREA
        # ======================================

        frame_area = ctk.CTkFrame(
            self.container,
            fg_color="transparent"
        )

        frame_area.pack(
            fill="both",
            expand=True
        )

        # ======================================
        # FORMULÁRIO
        # ======================================

        self.frame_reserva = ctk.CTkScrollableFrame(
            frame_area,
            width=390,
            corner_radius=18
        )

        self.frame_reserva.pack(
            side="left",
            fill="y",
            padx=(0, 15)
        )

        ctk.CTkLabel(
            self.frame_reserva,
            text="Dados da Reserva",
            font=("Arial", 21, "bold")
        ).pack(
            pady=(20, 20)
        )

        # ======================================
        # PROFESSOR
        # ======================================

        ctk.CTkLabel(
            self.frame_reserva,
            text="Professor",
            font=("Arial", 13, "bold")
        ).pack(
            anchor="w",
            padx=30
        )

        self.entry_professor = ctk.CTkEntry(
            self.frame_reserva,
            width=320,
            height=40,
            placeholder_text="Nome do professor"
        )

        self.entry_professor.pack(
            pady=(5, 15)
        )

        # ======================================
        # LABORATÓRIO
        # ======================================

        ctk.CTkLabel(
            self.frame_reserva,
            text="Laboratório",
            font=("Arial", 13, "bold")
        ).pack(
            anchor="w",
            padx=30
        )

        self.combo_laboratorio = ctk.CTkComboBox(
            self.frame_reserva,
            width=320,
            height=40,
            values=self.laboratorios,
            state="readonly"
        )

        self.combo_laboratorio.set(
            "Lab 1"
        )

        self.combo_laboratorio.pack(
            pady=(5, 15)
        )

        self.combo_laboratorio.configure(
            command=self.atualizar_horarios
        )

        # ======================================
        # DATA
        # ======================================

        ctk.CTkLabel(
            self.frame_reserva,
            text="Data",
            font=("Arial", 13, "bold")
        ).pack(
            anchor="w",
            padx=30
        )

        self.entry_data = ctk.CTkEntry(
            self.frame_reserva,
            width=320,
            height=40,
            placeholder_text="DD/MM/AAAA"
        )

        self.entry_data.pack(
            pady=(5, 15)
        )

        # Formatação automática

        self.entry_data.bind(
            "<KeyRelease>",
            self.formatar_data
        )

        # Atualização dos horários

        self.entry_data.bind(
            "<KeyRelease>",
            self.atualizar_horarios_evento,
            add="+"
        )

        # ======================================
        # HORÁRIO
        # ======================================

        ctk.CTkLabel(
            self.frame_reserva,
            text="Horário disponível",
            font=("Arial", 13, "bold")
        ).pack(
            anchor="w",
            padx=30
        )

        horarios_texto = [
            f"{inicio} - {fim}"
            for inicio, fim in self.horarios_disponiveis
        ]

        self.combo_horario = ctk.CTkComboBox(
            self.frame_reserva,
            width=320,
            height=40,
            values=horarios_texto,
            state="readonly"
        )

        self.combo_horario.set(
            horarios_texto[0]
        )

        self.combo_horario.pack(
            pady=(5, 15)
        )

        # ======================================
        # BOTÃO
        # ======================================

        self.botao_cadastrar = ctk.CTkButton(
            self.frame_reserva,
            text="✓  Cadastrar Reserva",
            width=320,
            height=45,
            corner_radius=10,
            font=("Arial", 14, "bold"),
            command=self.cadastrar_reserva
        )

        self.botao_cadastrar.pack(
            pady=8
        )

        # ======================================
        # DISPONIBILIDADE
        # ======================================

        ctk.CTkButton(
            self.frame_reserva,
            text="📅  Ver Disponibilidade",
            width=320,
            height=45,
            corner_radius=10,
            command=self.abrir_disponibilidade
        ).pack(
            pady=8
        )

        self.label_mensagem = ctk.CTkLabel(
            self.frame_reserva,
            text="",
            wraplength=320
        )

        self.label_mensagem.pack(
            pady=10
        )

        # ======================================
        # LISTA
        # ======================================

        self.frame_lista = ctk.CTkScrollableFrame(
            frame_area,
            corner_radius=18
        )

        self.frame_lista.pack(
            side="right",
            fill="both",
            expand=True,
            padx=(15, 0)
        )

        ctk.CTkLabel(
            self.frame_lista,
            text="📋 Reservas Cadastradas",
            font=("Arial", 22, "bold")
        ).pack(
            pady=(20, 5)
        )

        self.atualizar_lista()

    # ==========================================
    # ATUALIZAR HORÁRIOS
    # ==========================================

    def atualizar_horarios_evento(self, event=None):

        if not hasattr(
            self,
            "combo_laboratorio"
        ):
            return

        laboratorio = self.combo_laboratorio.get()

        self.atualizar_horarios(
            laboratorio
        )

    def atualizar_horarios(
        self,
        laboratorio
    ):

        if not hasattr(
            self,
            "combo_horario"
        ):
            return

        data = self.entry_data.get().strip()

        horarios_livres = []

        for inicio, fim in self.horarios_disponiveis:

            ocupado = self.horario_ocupado(
                laboratorio,
                data,
                inicio,
                fim
            )

            if not ocupado:

                horarios_livres.append(
                    f"{inicio} - {fim}"
                )

        if horarios_livres:

            self.combo_horario.configure(
                values=horarios_livres
            )

            self.combo_horario.set(
                horarios_livres[0]
            )

        else:

            self.combo_horario.configure(
                values=[
                    "Nenhum horário disponível"
                ]
            )

            self.combo_horario.set(
                "Nenhum horário disponível"
            )

    # ==========================================
    # CADASTRAR
    # ==========================================

    def cadastrar_reserva(self):

        professor = self.entry_professor.get().strip()
        laboratorio = self.combo_laboratorio.get()
        data = self.entry_data.get().strip()
        horario = self.combo_horario.get()
        
    # ======================================
    # VALIDAR DATA REAL
    # ======================================

        if not self.data_valida(data):

            self.label_mensagem.configure(
            text="✕ Data inválida. Digite uma data que realmente exista."
            )

            return


        # ======================================
        # LABORATÓRIO
        # ======================================

        if laboratorio not in self.laboratorios:

            self.label_mensagem.configure(
                text="✕ Selecione um laboratório válido."
            )

            return

        # ======================================
        # HORÁRIO
        # ======================================

        if horario == "Nenhum horário disponível":

            self.label_mensagem.configure(
                text="✕ Não há horários disponíveis para essa data."
            )

            return

        # ======================================
        # SEPARAR HORÁRIO
        # ======================================

        try:

            inicio, fim = horario.split(
                " - "
            )

        except ValueError:

            self.label_mensagem.configure(
                text="✕ Selecione um horário válido."
            )

            return

        # ======================================
        # VERIFICAR CONFLITO
        # ======================================

        if self.horario_ocupado(
            laboratorio,
            data,
            inicio,
            fim
        ):

            self.label_mensagem.configure(
                text="✕ Este horário já está ocupado."
            )

            self.atualizar_horarios(
                laboratorio
            )

            return

        # ======================================
        # CRIAR RESERVA
        # ======================================

        reserva = Reserva(
            professor,
            laboratorio,
            data,
            inicio,
            fim
        )

        sucesso, mensagem = (
            self.gerenciador.adicionar_reserva(
                reserva
            )
        )

        if sucesso:

            self.label_mensagem.configure(
                text="✓ " + mensagem
            )

            self.salvar_reservas()

            self.limpar_campos()

            self.atualizar_lista()

        else:

            self.label_mensagem.configure(
                text="✕ " + mensagem
            )

    # ==========================================
    # ATUALIZAR LISTA
    # ==========================================

    def atualizar_lista(self):

        if not hasattr(
            self,
            "frame_lista"
        ):
            return

        for widget in self.frame_lista.winfo_children():
            widget.destroy()

        if not self.gerenciador.reservas:

            ctk.CTkLabel(
                self.frame_lista,
                text="Nenhuma reserva cadastrada.",
                font=("Arial", 14)
            ).pack(
                pady=40
            )

            return

        for indice, reserva in enumerate(
            self.gerenciador.reservas
        ):

            card = ctk.CTkFrame(
                self.frame_lista,
                corner_radius=15
            )

            card.pack(
                fill="x",
                padx=15,
                pady=8
            )

            ctk.CTkLabel(
                card,
                text=f"📋 Reserva #{indice + 1}",
                font=("Arial", 17, "bold")
            ).pack(
                anchor="w",
                padx=20,
                pady=(15, 8)
            )

            texto = (
                f"Professor: {reserva.professor}\n"
                f"Laboratório: {reserva.laboratorio}\n"
                f"Data: {reserva.data}\n"
                f"Horário: {reserva.horario_inicio} - "
                f"{reserva.horario_fim}"
            )

            ctk.CTkLabel(
                card,
                text=texto,
                justify="left",
                anchor="w"
            ).pack(
                fill="x",
                padx=20,
                pady=5
            )

            ctk.CTkButton(
                card,
                text="✕  Cancelar Reserva",
                height=35,
                command=lambda i=indice:
                    self.cancelar_reserva(i)
            ).pack(
                padx=20,
                pady=(8, 15)
            )

    # ==========================================
    # CANCELAR
    # ==========================================

    def cancelar_reserva(self, indice):

        self.gerenciador.cancelar_reserva(
            indice
        )

        self.salvar_reservas()

        self.atualizar_lista()

        self.mostrar_dashboard()

    # ==========================================
    # LIMPAR CAMPOS
    # ==========================================

    def limpar_campos(self):

        self.entry_professor.delete(
            0,
            "end"
        )

        self.entry_data.delete(
            0,
            "end"
        )

        horarios_texto = [
            f"{inicio} - {fim}"
            for inicio, fim in self.horarios_disponiveis
        ]

        self.combo_horario.configure(
            values=horarios_texto
        )

        self.combo_horario.set(
            horarios_texto[0]
        )

    # ==========================================
    # DISPONIBILIDADE
    # ==========================================

    def abrir_disponibilidade(self):

        janela = ctk.CTkToplevel(self)

        janela.title(
            "Reservas Disponíveis"
        )

        janela.geometry(
            "750x650"
        )

        janela.transient(self)
        janela.grab_set()

        ctk.CTkLabel(
            janela,
            text="📅 Reservas Disponíveis",
            font=("Arial", 26, "bold")
        ).pack(
            pady=(25, 5)
        )

        ctk.CTkLabel(
            janela,
            text="Consulte os horários livres dos laboratórios",
            font=("Arial", 13)
        ).pack(
            pady=(0, 15)
        )

        # ======================================
        # DATA
        # ======================================

        frame_data = ctk.CTkFrame(
            janela,
            corner_radius=12
        )

        frame_data.pack(
            fill="x",
            padx=30,
            pady=10
        )

        ctk.CTkLabel(
            frame_data,
            text="Data:",
            font=("Arial", 13, "bold")
        ).pack(
            side="left",
            padx=(20, 10),
            pady=15
        )

        entry_data = ctk.CTkEntry(
            frame_data,
            width=180,
            placeholder_text="DD/MM/AAAA"
        )

        entry_data.pack(
            side="left",
            padx=10
        )

        # Formatação automática da data

        entry_data.bind(
            "<KeyRelease>",
            self.formatar_data
        )

        # ======================================
        # RESULTADOS
        # ======================================

        frame_resultados = ctk.CTkScrollableFrame(
            janela,
            corner_radius=15
        )

        frame_resultados.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=15
        )

        def atualizar():

            for widget in frame_resultados.winfo_children():
                widget.destroy()

            data = entry_data.get().strip()

            if not data:

                ctk.CTkLabel(
                    frame_resultados,
                    text="Digite uma data.",
                    font=("Arial", 14)
                ).pack(
                    pady=30
                )

                return
            
            if not self.data_valida(data):

                ctk.CTkLabel(
                    frame_resultados,
                    text="✕ Data inválida. Digite uma data que realmente exista.",
                    font=("Arial", 14)
                ).pack(
                    pady=30
                )

                return

            # ==================================
            # CADA LABORATÓRIO
            # ==================================

            for laboratorio in self.laboratorios:

                ctk.CTkLabel(
                    frame_resultados,
                    text=f"🧪 {laboratorio}",
                    font=("Arial", 18, "bold")
                ).pack(
                    anchor="w",
                    padx=15,
                    pady=(15, 8)
                )

                for inicio, fim in self.horarios_disponiveis:

                    ocupado = self.horario_ocupado(
                        laboratorio,
                        data,
                        inicio,
                        fim
                    )

                    if ocupado:

                        texto = (
                            f"❌  {inicio} - {fim}   OCUPADO"
                        )

                    else:

                        texto = (
                            f"✓  {inicio} - {fim}   DISPONÍVEL"
                        )

                    ctk.CTkLabel(
                        frame_resultados,
                        text=texto,
                        anchor="w",
                        font=("Arial", 13)
                    ).pack(
                        fill="x",
                        padx=25,
                        pady=3
                    )

        ctk.CTkButton(
            frame_data,
            text="Consultar",
            width=130,
            command=atualizar
        ).pack(
            side="left",
            padx=10
        )

    # ==========================================
    # VERIFICAR HORÁRIO OCUPADO
    # ==========================================

    def horario_ocupado(
        self,
        laboratorio,
        data,
        inicio,
        fim
    ):

        if not data:
            return False

        try:

            novo_inicio = datetime.strptime(
                inicio,
                "%H:%M"
            ).time()

            novo_fim = datetime.strptime(
                fim,
                "%H:%M"
            ).time()

        except ValueError:

            return False

        for reserva in self.gerenciador.reservas:

            if (
                reserva.laboratorio.strip().lower()
                == laboratorio.strip().lower()
                and
                reserva.data.strip()
                == data.strip()
            ):

                try:

                    inicio_existente = datetime.strptime(
                        reserva.horario_inicio,
                        "%H:%M"
                    ).time()

                    fim_existente = datetime.strptime(
                        reserva.horario_fim,
                        "%H:%M"
                    ).time()

                except ValueError:

                    continue

                # Verifica se os horários se sobrepõem

                if (
                    novo_inicio < fim_existente
                    and
                    novo_fim > inicio_existente
                ):

                    return True

        return False


# ==============================================
# INICIAR
# ==============================================

if __name__ == "__main__":

    app = App()
    app.mainloop()