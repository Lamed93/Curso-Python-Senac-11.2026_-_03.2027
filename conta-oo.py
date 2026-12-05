# 1. Criando classe
class ContaBancaria:
    def __init__(self, titular, conta, saldo=0.0):
        self.titular = titular
        self.conta = conta
        self.saldo = saldo
    
    # 2. Definindo métodos de interação com a conta bancária
    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor

    def sacar(self, valor):
        if 0 < valor <= self.saldo:
            self.saldo -= valor
            return True
        return False

    def extrato(self):
        print(f"{self.titular} | Saldo: R$ {self.saldo:.2f}")

    def transferir(self, valor, destino):
        if self.sacar(valor):
            destino.depositar(valor)

# 3. Instanciando (criando) os objetos
c1 = ContaBancaria("Ana Silva", "1001-2", 1500.0)
c2 = ContaBancaria("Carlos Souza", "1002-0", 3200.5)

# 4. Chamando atributos pelo operador ponto (.)
# print(c1.titular) # Saída: Ana Silva
# print(c2.saldo)   # Saída: 3200.5

# 5. Chamando os métodos nos objetos criados:
c1.depositar(500.0)
c1.sacar(200.0)
c1.extrato() # Saída: Ana Silva | Saldo: R$ 1800.00
c1.transferir(300.0, c2)
c1.extrato(); c2.extrato() # ; continua a linha de baixo.