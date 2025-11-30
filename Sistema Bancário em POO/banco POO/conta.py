class Conta:
    def __init__(self, nome, numero, senha, saldo_inicial):
        self.__nome = nome
        self.__numero = numero
        self.__senha = senha
        self.__saldo = saldo_inicial

    # Retorna o nome da conta (somente leitura)
    @property
    def nome(self):
        return self.__nome

    # Retorna o número da conta
    @property
    def numero(self):
        return self.__numero

    # Retorna o saldo atual
    @property
    def saldo(self):
        return self.__saldo

    # Método para depósito
    def depositar(self, valor):
        if valor <= 0:
            print("Valor inválido.")
        else:
            self.__saldo += valor
            print("Depósito realizado com sucesso!")

    # Método para saque
    def sacar(self, valor):
        taxa = 2.50
        total = valor + taxa

        if valor <= 0:
            print("Valor inválido.")
        elif self.__saldo >= total:
            self.__saldo -= total
            print("Saque realizado com sucesso!")
        else:
            print("Saldo insuficiente.")

    # Método para transferência
    def transferir(self, valor, conta_destino):
        taxa = 1.00
        total = valor + taxa

        if valor <= 0:
            print("Valor inválido.")
        elif self.__saldo >= total:
            self.__saldo -= total
            conta_destino.__saldo += valor
            print("Transferência realizada com sucesso!")
        else:
            print("Saldo insuficiente.")
