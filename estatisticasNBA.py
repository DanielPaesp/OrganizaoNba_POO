
class Jogador:
    def __init__(self, nome, numero):
        self.__nome = ""
        self.__numero = 0
        self.set_nome(nome)
        self.set_numero(numero)

    def get_nome(self):
        return self.__nome

    def set_nome(self, nome):
        if isinstance(nome, str) and len(nome.strip()) >= 3:
            self.__nome = nome.strip()
        else:
            raise ValueError("O nome deve ter pelo menos 3 caracteres.")

    def get_numero(self):
        return self.__numero

    def set_numero(self, numero):
        if isinstance(numero, int) and not isinstance(numero, bool) and 0 < numero <= 99:
            self.__numero = numero
        else:
            raise ValueError("O número deve ser entre 1 e 99.")

    def apresentar(self):
        print(f"Jogador: {self.get_nome()}")


class JogadorTitular(Jogador):
    def apresentar(self):
        print(f"Titular: {self.get_nome()} - Número: {self.get_numero()}")


class JogadorReserva(Jogador):
    def apresentar(self):
        print(f"Reserva: {self.get_nome()} - Número: {self.get_numero()}")


if __name__ == "__main__":
    jogadores = []

    while True:
        print("\n===== SISTEMA DE JOGADORES DE BASQUETE =====")
        print("1 - Cadastrar jogador")
        print("2 - Listar jogadores")
        print("3 - Sair")

        try:
            opcao = int(input("Escolha uma opção: "))
        except ValueError:
            print("Erro: digite um número válido.")
            continue

        if opcao == 1:
            try:
                nome = input("Nome do jogador: ")
                numero = int(input("Número do jogador: "))
                tipo = input("Tipo (titular/reserva): ").strip().lower()

                if tipo == "titular":
                    jogador = JogadorTitular(nome, numero)
                elif tipo == "reserva":
                    jogador = JogadorReserva(nome, numero)
                else:
                    print("Tipo inválido. Digite titular ou reserva.")
                    continue

                jogadores.append(jogador)
                print("Jogador cadastrado com sucesso!")

            except ValueError as erro:
                print(f"Não foi possível cadastrar: {erro}")

        elif opcao == 2:
            if not jogadores:
                print("Nenhum jogador cadastrado.")
            else:
                print("\n===== JOGADORES CADASTRADOS =====")
                for jogador in jogadores:
                    jogador.apresentar()

        elif opcao == 3:
            print("Programa encerrado.")
            break

        else:
            print("Opção inválida. Escolha entre 1 e 3.")
