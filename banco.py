from datetime import datetime

class Cliente:
    """Representa o titular da conta (Composição)."""

    def __init__(self, nome: str, cpf: str):
        self.nome = nome
        self.cpf = cpf

    def __str__(self) -> str:
        return f"{self.nome} (CPF: {self.cpf})"


class Conta:
    """Classe base que define a estrutura e regras gerais de uma conta."""
    def __init__(self, numero: int, titular: Cliente, agencia: str = "0001"):
        self.agencia = agencia
        self.numero = numero
        self.titular = titular
        self._saldo = 0.0  # Atributo protegido (encapsulamento)
        self._ativa = True
        self._historico = []

    @property
    def saldo(self) -> float:
        """Permite leitura do saldo, mas bloqueia atribuição direta."""
        return self._saldo

    @property
    def ativa(self) -> bool:
        return self._ativa

    def encerrar_conta(self) -> bool:
        """Regra: Só permite encerrar se o saldo estiver zerado."""
        if self._saldo != 0:
            print(f"[ERRO] Não é possível encerrar a conta {self.numero}. Saldo atual: R$ {self._saldo:.2f}")
            return False
        self._ativa = False
        self._registrar_historico("Encerramento de conta", 0.0)
        print(f"[OK] Conta {self.numero} encerrada com sucesso.")
        return True

    def _registrar_historico(self, tipo: str, valor: float) -> None:
        data_hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        self._historico.append({
            "data": data_hora,
            "tipo": tipo,
            "valor": valor
        })

    def depositar(self, valor: float) -> bool:
        if not self._ativa:
            print("[ERRO] Operação negada: conta inativa.")
            return False

        if valor <= 0:
            print("[ERRO] Operação negada: o valor do depósito deve ser maior que zero.")
            return False

        self._saldo += valor
        self._registrar_historico("Depósito", valor)
        print(f"[OK] Depósito de R$ {valor:.2f} realizado na conta {self.numero}.")
        return True

    def sacar(self, valor: float) -> bool:
        if not self._ativa:
            print("[ERRO] Operação negada: conta inativa.")
            return False

        if valor <= 0:
            print("[ERRO] Operação negada: o valor do saque deve ser positivo.")
            return False

        if valor > self._saldo:
            print(f"[ERRO] Saldo insuficiente! Tentativa: R$ {valor:.2f} | Disponível: R$ {self._saldo:.2f}")
            return False

        self._saldo -= valor
        self._registrar_historico("Saque", -valor)
        print(f"[OK] Saque de R$ {valor:.2f} realizado na conta {self.numero}.")
        return True

    def transferir(self, valor: float, conta_destino: "Conta") -> bool:
        if not conta_destino.ativa:
            print("[ERRO] Transferência negada: conta de destino está inativa.")
            return False
        
        if self.numero == conta_destino.numero:
            print("[ERRO] Transferência negada: não é possível transferir para a mesma conta.")
            return False
        print(f"\n--- Iniciando transferência de R$ {valor:.2f} (Conta {self.numero} -> Conta {conta_destino.numero}) ---")
        if self.sacar(valor):
            conta_destino.depositar(valor)
            self._registrar_historico(f"Transferência enviada p/ CC {conta_destino.numero}", -valor)
            return True

        print("[FALHA] Transferência cancelada.")
        return False

    def exibir_extrato(self) -> None:
        print("\n" + "=" * 45)
        print(f"EXTRATO - AG: {self.agencia} | CONTA: {self.numero}")
        print(f"Titular: {self.titular}")
        print("=" * 45)

        if not self._historico:
            print("Nenhuma movimentação registrada.")
        else:
            for item in self._historico:
                sinal = "+" if item["valor"] > 0 else ""
                print(f"{item['data']} | {item['tipo']:<22} | {sinal}R$ {item['valor']:.2f}")

        print("-" * 45)
        print(f"SALDO ATUAL: R$ {self._saldo:.2f}")
        print("=" * 45 + "\n")


class ContaCorrente(Conta):
    """
    Especialização (Herança) da classe Conta com regras específicas de Conta Corrente:
    - Cheque especial (limite)
    - Teto máximo por saque
    - Quantidade máxima de saques diários
    """

    def __init__(
        self,
        numero: int,
        titular: Cliente,
        limite_cheque_especial: float = 500.0,
        limite_por_saque: float = 1000.0,
        max_saques_diarios: int = 3,
    ):
        super().__init__(numero, titular)
        self.limite_cheque_especial = limite_cheque_especial
        self.limite_por_saque = limite_por_saque
        self.max_saques_diarios = max_saques_diarios
        self._saques_realizados = 0

    def sacar(self, valor: float) -> bool:
        """Sobrescrita (Polimorfismo) adicionando regras de Conta Corrente."""
        if not self._ativa:
            print("[ERRO] Operação negada: conta corrente inativa.")
            return False

        if valor <= 0:
            print("[ERRO] Operação negada: o valor do saque deve ser maior que zero.")
            return False

        if self._saques_realizados >= self.max_saques_diarios:
            print(f"[ERRO] Limite diário de {self.max_saques_diarios} saques atingido.")
            return False

        if valor > self.limite_por_saque:
            print(f"[ERRO] Valor excede o limite máximo por saque (R$ {self.limite_por_saque:.2f}).")
            return False

        saldo_total_disponivel = self._saldo + self.limite_cheque_especial
        if valor > saldo_total_disponivel:
            print(
                f"[ERRO] Saldo + Cheque Especial insuficientes! "
                f"Tentativa: R$ {valor:.2f} | Disponível: R$ {saldo_total_disponivel:.2f}"
            )
            return False

        self._saldo -= valor
        self._saques_realizados += 1
        self._registrar_historico("Saque CC", -valor)
        print(f"[OK] Saque de R$ {valor:.2f} realizado. (Saque {self._saques_realizados}/{self.max_saques_diarios})")
        return True

    def exibir_extrato(self) -> None:
        super().exibir_extrato()
        disponivel = self._saldo + self.limite_cheque_especial
        print(f"Limite Cheque Especial: R$ {self.limite_cheque_especial:.2f}")
        print(f"Total disponível para uso: R$ {disponivel:.2f}\n")


# ==========================================
# BLOCO DE TESTES DAS REGRAS DE NEGÓCIO
# ==========================================
if __name__ == "__main__":
    # 1. Instanciando clientes
    cliente1 = Cliente("Ana Silva", "111.222.333-44")
    cliente2 = Cliente("Carlos Souza", "555.666.777-88")

    # 2. Instanciando contas correntes
    cc_ana = ContaCorrente(numero=1001, titular=cliente1, limite_cheque_especial=300.0)
    cc_carlos = ContaCorrente(numero=1002, titular=cliente2, limite_cheque_especial=0.0)

    # 3. Testando bloqueios e validações
    cc_ana.sacar(50.0)          # Usa parte do cheque especial (saldo fica -50.00)
    cc_ana.sacar(300.0)         # Falha: só restam R$ 250,00 de limite
    cc_ana.depositar(-100.0)    # Falha: valor negativo
    cc_ana.depositar(550.0)     # Saldo volta para +500.00

    # 4. Testando transferência entre objetos
    cc_ana.transferir(200.0, cc_carlos)

    # 5. Exibindo extratos finais
    cc_ana.exibir_extrato()
    cc_carlos.exibir_extrato()