from datetime import datetime, date
import re


class Reserva:

    def __init__(
        self,
        professor,
        laboratorio,
        data,
        horario_inicio,
        horario_fim
    ):
        self.professor = professor
        self.laboratorio = laboratorio
        self.data = data
        self.horario_inicio = horario_inicio
        self.horario_fim = horario_fim


class GerenciadorReservas:

    def __init__(self):

        self.reservas = []

    def validar_campos(self, reserva):

        if not reserva.professor:

            return False, (
                "O nome do professor é obrigatório."
            )

        # Não permite números no nome
        if not re.fullmatch(
            r"[A-Za-zÀ-ÿ\s]+",
            reserva.professor
        ):

            return False, (
                "O nome do professor deve conter "
                "apenas letras."
            )

        if not reserva.laboratorio:

            return False, (
                "O laboratório é obrigatório."
            )

        if not reserva.data:

            return False, (
                "A data é obrigatória."
            )

        if not reserva.horario_inicio:

            return False, (
                "O horário de início é obrigatório."
            )

        if not reserva.horario_fim:

            return False, (
                "O horário de término é obrigatório."
            )

        return True, (
            "Campos preenchidos corretamente."
        )

    def validar_data(self, data):

        try:

            data_reserva = datetime.strptime(
                data,
                "%d/%m/%Y"
            ).date()

            if data_reserva < date.today():

                return False, (
                    "A data da reserva não pode ser "
                    "anterior à data atual."
                )

            return True, "Data válida."

        except ValueError:

            return False, (
                "Data inválida. Use o formato DD/MM/AAAA."
            )

    def validar_horarios(
        self,
        horario_inicio,
        horario_fim
    ):

        try:

            inicio = datetime.strptime(
                horario_inicio,
                "%H:%M"
            ).time()

            fim = datetime.strptime(
                horario_fim,
                "%H:%M"
            ).time()

            if fim <= inicio:

                return False, (
                    "O horário de término deve ser "
                    "posterior ao horário de início."
                )

            return True, "Horários válidos."

        except ValueError:

            return False, (
                "Horário inválido. Use o formato HH:MM."
            )

    def verificar_conflito(self, reserva):

        novo_inicio = datetime.strptime(
            reserva.horario_inicio,
            "%H:%M"
        ).time()

        novo_fim = datetime.strptime(
            reserva.horario_fim,
            "%H:%M"
        ).time()

        for reserva_existente in self.reservas:

            if (
                reserva_existente.laboratorio
                == reserva.laboratorio
                and
                reserva_existente.data
                == reserva.data
            ):

                inicio_existente = datetime.strptime(
                    reserva_existente.horario_inicio,
                    "%H:%M"
                ).time()

                fim_existente = datetime.strptime(
                    reserva_existente.horario_fim,
                    "%H:%M"
                ).time()

                if (
                    novo_inicio < fim_existente
                    and novo_fim > inicio_existente
                ):

                    return True

        return False

    def adicionar_reserva(self, reserva):

        valido, mensagem = (
            self.validar_campos(reserva)
        )

        if not valido:

            return False, mensagem

        valido, mensagem = (
            self.validar_data(
                reserva.data
            )
        )

        if not valido:

            return False, mensagem

        valido, mensagem = (
            self.validar_horarios(
                reserva.horario_inicio,
                reserva.horario_fim
            )
        )

        if not valido:

            return False, mensagem

        if self.verificar_conflito(reserva):

            return False, (
                "Já existe uma reserva conflitante "
                "para este laboratório nesse horário."
            )

        self.reservas.append(reserva)

        return True, (
            "Reserva cadastrada com sucesso."
        )

    def cancelar_reserva(self, indice):

        self.reservas.pop(indice)