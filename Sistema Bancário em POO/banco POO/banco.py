from conta import Conta

class Banco:
    def __init__(self):
        self.contas = []

    # Criar uma nova conta
    def criar_conta(self, nome, numero, senha, saldo_inicial):
        nova_conta = Conta(nome, numero, senha, saldo_inicial)
        self.contas.append(nova_conta)
        print(f"Conta criada com sucesso para {nome}!")
        return nova_conta

    # Buscar conta pelo número
    def buscar_conta(self, numero):
        for conta in self.contas:
            if conta.numero == numero:
                return conta
        return None

    # Realizar login
    def login(self, numero, senha):
        conta = self.buscar_conta(numero)
        if conta is None:
            print("Conta não encontrada.")
            return None
        if conta._Conta__senha != senha: 
            print("Senha incorreta.")
            return None

        print(f"Login realizado com sucesso! Bem-vindo(a), {conta.nome}.")
        return conta
