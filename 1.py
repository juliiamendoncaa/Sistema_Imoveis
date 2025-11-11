
import csv
import os

def salvar_csv_seguro(nome_base, dados):
    contador = 1
    nome_arquivo = nome_base

    while True:
        try:
            with open(nome_arquivo, "w", newline='', encoding="utf-8-sig") as f:
                escritor = csv.writer(f, delimiter=';')
                escritor.writerow(["Mês", "Aluguel (R$)", "Parcela Contrato (R$)", "Total Mensal (R$)"])
                for linha in dados:
                    escritor.writerow([
                        linha[0],
                        f"{linha[1]:.2f}".replace('.', ','),
                        f"{linha[2]:.2f}".replace('.', ','),
                        f"{linha[3]:.2f}".replace('.', ',')
                    ])
            print(f"\n✅ Arquivo salvo com sucesso: {nome_arquivo}")
            print("👉 Você pode abrir o arquivo diretamente no Excel.")
            break
        except PermissionError:
            nome_arquivo = f"orcamento_imobiliaria_{contador}.csv"
            contador += 1
        except Exception as e:
            print("Erro ao salvar o arquivo:", e)
            break

def gerar_orcamento():
    print("=== SISTEMA DE ORÇAMENTO DE ALUGUEL - IMOBILIÁRIA R.M ===\n")

    # Tipo de imóvel
    print("Selecione o tipo de imóvel:")
    print("1 - Apartamento")
    print("2 - Casa")
    print("3 - Estúdio")
    tipo_opcao = input("Digite o número da opção: ")

    if tipo_opcao == "1":
        tipo = "Apartamento"
        valor_base = 700.00
    elif tipo_opcao == "2":
        tipo = "Casa"
        valor_base = 900.00
    elif tipo_opcao == "3":
        tipo = "Estúdio"
        valor_base = 1200.00
    else:
        print("Opção inválida!")
        return

    # Quartos
    quartos = int(input("Digite a quantidade de quartos (1 ou 2): "))
    if tipo == "Apartamento" and quartos == 2:
        valor_base += 200.00
    elif tipo == "Casa" and quartos == 2:
        valor_base += 250.00

    # Garagem
    if tipo in ["Apartamento", "Casa"]:
        garagem = input("Deseja incluir vaga de garagem? (s/n): ").lower()
        if garagem == "s":
            valor_base += 300.00
    else:  # Estúdio
        vagas = int(input("Quantas vagas de estacionamento deseja? (0, 2 ou mais): "))
        if vagas >= 2:
            extra = vagas - 2
            valor_base += 250.00 + (extra * 60.00)
        elif vagas == 1:
            valor_base += 250.00

    # Crianças
    crianca = input("O cliente possui crianças? (s/n): ").lower()
    if tipo == "Apartamento" and crianca == "n":
        valor_base *= 0.95  # desconto de 5%

    # Contrato
    contrato_valor = 2000.00
    parcelas = int(input("Deseja parcelar o contrato em quantas vezes (1 a 5): "))
    if parcelas < 1:
        parcelas = 1
    if parcelas > 5:
        parcelas = 5
    parcela_contrato = round(contrato_valor / parcelas, 2)

    # Resultado
    print("\n=== RESUMO DO ORÇAMENTO ===")
    print(f"Tipo: {tipo}")
    print(f"Quartos: {quartos}")
    print(f"Aluguel mensal: R$ {valor_base:.2f}")
    print(f"Contrato: R$ {contrato_valor:.2f} ({parcelas}x de R$ {parcela_contrato:.2f})")

    # Gera planilha de 12 meses
    orcamento = []
    for mes in range(1, 13):
        contrato_mes = parcela_contrato if mes <= parcelas else 0.0
        total_mes = valor_base + contrato_mes
        orcamento.append([mes, valor_base, contrato_mes, total_mes])

    # Exibe os primeiros meses
    print("\n--- PRIMEIROS MESES ---")
    for linha in orcamento[:6]:
        print(f"Mês {linha[0]}: Aluguel R$ {linha[1]:.2f} | Contrato R$ {linha[2]:.2f} | Total R$ {linha[3]:.2f}")

    # Salvar CSV formatado para Excel
    salvar = input("\nDeseja salvar o orçamento em planilha Excel (CSV)? (s/n): ").lower()
    if salvar == "s":
        salvar_csv_seguro("orcamento_imobiliaria.csv", orcamento)

    print("\nOrçamento finalizado. Obrigado por usar o sistema da Imobiliária R.M!\n")



if __name__ == "__main__":
    gerar_orcamento()
