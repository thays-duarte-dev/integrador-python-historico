def salvar_demanda(texto):
    # O modo 'a' significa 'append' (acrescentar), para não apagar o que já existe
    with open("historico_demandas.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(f"Demanda: {texto}\n")
    print("✅ Demanda salva com sucesso no histórico!")

# Testando a função
nova_demanda = input("O que o cliente deseja hoje? ")
salvar_demanda(nova_demanda)
