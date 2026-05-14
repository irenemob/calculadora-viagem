# primeiro, pensei em inputs para que todas as infos sejam retidas
valor_total = float(input("Insira o orçamento total disponível para a viagem: "))
local = str(input('Agora insira a cidade destino: '))
valor_passagem = float(input('Insira o valor, em reais, gasto nas passagens: '))
valor_hosp = float(input('Insira o valor, em euros, da diária de sua hospedagem: '))
dias = int(input(f'Por fim, diga quantos dias pretende ficar em {local}: '))

# agora, crio a lista para lidar com os problemas do 0 ou negativos 

informacoes = [valor_total , valor_passagem , valor_hosp , dias]

for valor in informacoes:
    if valor < 0:
        print('ERRO! Valores negativos não são permitidos! (e nem possíveis, rs)')
        quit() 
# agora, fiquei coom a pulga atras da orelha com os valores 0, mas nao posso proibir pq tem como haver gratuidades.
#  resolvi aplicando um elif para as possiveis cortesias ou para avisar o erro da pessoa
# deixei o valor total e dias de fora pq esses tb nao podem ser 0, mas não vou encerrar o programa com eles pq não esta na regra

custos = [valor_total, valor_passagem]

for valor in custos:
    if valor == 0:
        print('Aviso: Você digitou um custo zero. Isso será assumido como cortesia.')
# agora, preparando os calculos

#cotação do euro

conversão = valor_hosp * 6.1 

hosp_reais = conversão * dias

#somando custos totais 

tudo = hosp_reais + valor_passagem


# verificando viabilidade da viagem
viavel = tudo <= valor_total and dias > 0

# relatoriozinho (.2f pra nao ficar numeros imensos, .upper pra ficar bonitinho)
print(f"\n--- RELATÓRIO: VIAGEM PARA {local.upper()} ---")
print(f"Orçamento disponível: R$ {valor_total:.2f}")
print(f"Custo total estimado: R$ {tudo:.2f}")

# resposta final , mostranado a sobra ou quanto falta
if viavel:
    print("Viável = True. \nA viagem é possível! Pode arrumar as malas :D !")
    sobra = valor_total - tudo 
    print(f'E ainda sobraram R$ {sobra:.2f} para aproveitar!')
else:
    print("Viável = False. \nA viagem não é possível. :(")
    if tudo > valor_total:
        prejuízo = tudo - valor_total
        print(f"Você precisa juntar R$ {prejuízo:.2f} para fazer essa viagem.\nNão desanima!! Uma hora você chega lá!")

    
