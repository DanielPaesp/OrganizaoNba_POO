
class Jogador:
    # Classe principal que representa um jogador de basquete
    def __init__(self, nome, numero):
        # Encapsulamento: os atributos são privados por causa dos dois underlines
        self.__nome = ""
        self.__numero = 0

        # Os valores passam pelos métodos setters para serem validados
        self.set_nome(nome)
        self.set_numero(numero)

    # Getters: permitem acessar os atributos privados
    def get_nome(self):
        return self.__nome

    def set_nome(self, nome):
        # Setter: verifica se o nome possui pelo menos 3 caracteres
        if isinstance(nome, str) and len(nome.strip()) >= 3:
            self.__nome = nome.strip()
        else:
            raise ValueError("O nome deve ter pelo menos 3 caracteres.")

    def get_numero(self):
        return self.__numero

    def set_numero(self, numero):
        # Valida se o número está entre 1 e 99
        if isinstance(numero, int) and not isinstance(numero, bool) and 0 < numero <= 99:
            self.__numero = numero
        else:
            raise ValueError("O número deve ser entre 1 e 99.")

    # Método que apresenta as informações do jogador
    def apresentar(self):
        print(f"Jogador: {self.get_nome()}")


# Herança: as duas classes abaixo herdam características de Jogador
class JogadorTitular(Jogador):
    # Polimorfismo: modifica o método apresentar da classe principal
    def apresentar(self):
        print(f"Titular: {self.get_nome()} - Número: {self.get_numero()}")


class JogadorReserva(Jogador):
    # Polimorfismo: apresenta as informações de uma maneira diferente
    def apresentar(self):
        print(f"Reserva: {self.get_nome()} - Número: {self.get_numero()}")


if __name__ == "__main__":
    # Lista que guarda todos os jogadores cadastrados
    jogadores = []

    # O sistema continua funcionando até o usuário escolher sair
    while True:
        print("\n===== SISTEMA DE JOGADORES DE BASQUETE =====")
        print("1 - Cadastrar jogador")
        print("2 - Listar jogadores")
        print("3 - Sair")

        # Tratamento de exceção para evitar erro caso a opção não seja um número
        try:
            opcao = int(input("Escolha uma opção: "))
        except ValueError:
            print("Erro: digite um número válido.")
            continue

        if opcao == 1:
            # Tenta cadastrar o jogador e trata possíveis erros de validação
            try:
                nome = input("Nome do jogador: ")
                numero = int(input("Número do jogador: "))
                tipo = input("Tipo (titular/reserva): ").strip().lower()

                # Cria o objeto de acordo com o tipo escolhido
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
            # Verifica se existem jogadores antes de listar
            if not jogadores:
                print("Nenhum jogador cadastrado.")
            else:
                print("\n===== JOGADORES CADASTRADOS =====")

                # Percorre a lista e chama apresentar para cada jogador
                # O polimorfismo faz cada tipo apresentar suas próprias informações
                for jogador in jogadores:
                    jogador.apresentar()

        elif opcao == 3:
            print("Programa encerrado.")
            break

        else:
            print("Opção inválida. Escolha entre 1 e 3.")
