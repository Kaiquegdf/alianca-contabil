class MotorContabilAlianca:
    def __init__(self):
        self.contas = {
            "1.1.01": {"nome": "Caixa", "grupo": "ATIVO_CIRCULANTE", "natureza": "D", "saldo": 0.0},
            "1.1.02": {"nome": "Bancos Conta Movimento", "grupo": "ATIVO_CIRCULANTE", "natureza": "D", "saldo": 0.0},
            "1.1.03": {"nome": "Contas a Receber", "grupo": "ATIVO_CIRCULANTE", "natureza": "D", "saldo": 0.0},
            "1.1.04": {"nome": "Estoques de Mercadorias", "grupo": "ATIVO_CIRCULANTE", "natureza": "D", "saldo": 0.0},
            "1.2.01": {"nome": "Veículos", "grupo": "ATIVO_NAO_CIRCULANTE", "natureza": "D", "saldo": 0.0},
            "1.2.02": {"nome": "Máquinas e Equipamentos", "grupo": "ATIVO_NAO_CIRCULANTE", "natureza": "D", "saldo": 0.0},
            "2.1.01": {"nome": "Fornecedores", "grupo": "PASSIVO_CIRCULANTE", "natureza": "C", "saldo": 0.0},
            "2.1.02": {"nome": "Empréstimos e Financiamentos", "grupo": "PASSIVO_CIRCULANTE", "natureza": "C", "saldo": 0.0},
            "2.1.03": {"nome": "Impostos a Pagar", "grupo": "PASSIVO_CIRCULANTE", "natureza": "C", "saldo": 0.0},
            "3.1.01": {"nome": "Capital Social", "grupo": "PATRIMONIO_LIQUIDO", "natureza": "C", "saldo": 0.0},
            "3.1.02": {"nome": "Lucros ou Prejuízos Acumulados", "grupo": "PATRIMONIO_LIQUIDO", "natureza": "C", "saldo": 0.0},
            "4.1.01": {"nome": "Receita de Vendas", "grupo": "RECEITA", "natureza": "C", "saldo": 0.0},
            "5.1.01": {"nome": "Custo das Mercadorias Vendidas (CMV)", "grupo": "DESPESA", "natureza": "D", "saldo": 0.0},
            "5.1.02": {"nome": "Despesas Operacionais", "grupo": "DESPESA", "natureza": "D", "saldo": 0.0},
            "5.1.03": {"nome": "Despesas Administrativas", "grupo": "DESPESA", "natureza": "D", "saldo": 0.0},
        }
        self.lancamentos = []

    def registrar_lancamento(self, data, historico, conta_debito, valor_debito, conta_credito, valor_credito):
        if round(valor_debito, 2) != round(valor_credito, 2) or valor_debito <= 0:
            raise ValueError("Erro Contábil: Soma dos Débitos difere da soma dos Créditos.")

        deb = self.contas[conta_debito]
        cred = self.contas[conta_credito]

        deb["saldo"] += valor_debito if deb["natureza"] == "D" else -valor_debito
        cred["saldo"] += valor_credito if cred["natureza"] == "C" else -valor_credito

        self.lancamentos.append({
            "data": data, "historico": historico,
            "debito": conta_debito, "credito": conta_credito, "valor": valor_debito
        })

    def gerar_dre(self):
        receitas = sum(c["saldo"] for c in self.contas.values() if c["grupo"] == "RECEITA")
        despesas = sum(c["saldo"] for c in self.contas.values() if c["grupo"] == "DESPESA")
        return {"receitas": receitas, "despesas": despesas, "resultado_liquido": receitas - despesas}

    def gerar_balanco(self):
        ativo = sum(c["saldo"] for c in self.contas.values() if c["grupo"].startswith("ATIVO"))
        passivo = sum(c["saldo"] for c in self.contas.values() if c["grupo"].startswith("PASSIVO"))
        resultado = self.gerar_dre()["resultado_liquido"]
        pl = sum(c["saldo"] for c in self.contas.values() if c["grupo"] == "PATRIMONIO_LIQUIDO") + resultado
        return {"ativo": ativo, "passivo": passivo, "patrimonio_liquido": pl, "equilibrado": round(ativo, 2) == round(passivo + pl, 2)}


if __name__ == "__main__":
    sistema = MotorContabilAlianca()
    sistema.registrar_lancamento("2026-12-08", "Venda à vista", "1.1.01", 10000.00, "4.1.01", 10000.00)
    sistema.registrar_lancamento("2026-12-08", "Reconhecimento CMV", "5.1.01", 4000.00, "1.1.01", 4000.00)
    sistema.registrar_lancamento("2026-12-08", "Despesa operacional", "5.1.02", 1000.00, "1.1.01", 1000.00)
    print("DRE:", sistema.gerar_dre())
    print("Balanço:", sistema.gerar_balanco())
