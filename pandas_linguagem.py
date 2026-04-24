#Pandas: import pandas as pd
#Manipula dados de planilhas ou tabelas.

#Series: transforma os dados em uma coluna.
'''
import pandas as pd
 
# Criando uma Series a partir de uma lista
notas = pd.Series([7.5, 8.0, 6.5, 9.0], 
                   index=['Ana', 'Bruno', 'Clara', 'Diego'])
print(notas)
# Ana      7.5
# Bruno    8.0
# Clara    6.5
# Diego    9.0
# dtype: float64
 
# Acessando valores
print(notas['Bruno'])      # 8.0
print(notas[notas >= 7])   # Ana, Bruno e Diego
'''
'''
•🎀-----------------------------------🎀-------------------------------------🎀•
'''
#DataFrames: Forma a tabela completa.
# A partir de um dicionário.
'''
import pandas as pd
 
dados = {
    'jogo': ['The Witcher 3', 'Celeste', 'Hades', 'Stardew Valley', 'Hollow Knight'],
    'genero': ['RPG', 'Plataforma', 'Roguelike', 'Simulação', 'Metroidvania'],
    'nota_metacritic': [93, 91, 93, 89, 90],
    'preco_reais': [79.90, 36.99, 46.99, 24.99, 27.99],
    'ano_lancamento': [2015, 2018, 2020, 2016, 2017]
}
 
df = pd.DataFrame(dados) #Cria o DataFrame.
print(df) #Printa o DataFrame.

#                  jogo       genero  nota_metacritic  preco_reais  ano_lancamento
#     0   The Witcher 3          RPG               93        79.90            2015
#     1         Celeste   Plataforma               91        36.99            2018
#     2           Hades    Roguelike               93        46.99            2020
#     3  Stardew Valley    Simulação               89        24.99            2016
#     4   Hollow Knight Metroidvania               90        27.99            2017

•🎀-----------------------------------🎀-------------------------------------🎀•
'''

#Lendo arquivo CSV.

conteudo = """jogo,genero,nota,preco,ano,plataforma
The Witcher 3,RPG,93,79.90,2015,PC
Celeste,Plataforma,91,36.99,2018,Multi
Hades,Roguelike,93,46.99,2020,Multi
Stardew Valley,Simulação,89,24.99,2016,Multi
Hollow Knight,Metroidvania,90,27.99,2017,Multi
Elden Ring,RPG,96,199.90,2022,Multi
Undertale,RPG,92,21.99,2015,PC
Cuphead,Plataforma,86,37.99,2017,Multi
Dead Cells,Roguelike,89,49.90,2018,Multi
Terraria,Sandbox,83,17.99,2011,PC
Minecraft,Sandbox,93,119.90,2011,Multi
Disco Elysium,RPG,97,69.90,2019,PC
Portal 2,Puzzle,95,19.99,2011,PC
Ori and the Blind Forest,Metroidvania,88,39.99,2015,Multi
Shovel Knight,Plataforma,90,54.90,2014,Multi"""
 
with open('jogos.csv', 'w', encoding='utf-8') as f:
    f.write(conteudo)
 
print("Arquivo jogos.csv criado!")

import pandas as pd
 
df = pd.read_csv('jogos.csv')
print(df)

# Primeiras 5 linhas
print(df.head())

# Últimas 3 linhas
print(df.tail(3))
 
# Dimensões: (linhas, colunas)  Todas as linhas e colunas.
print(df.shape)  # (15, 6)
 
# Informações sobre tipos e valores nulos
print(df.info())
 
# Estatísticas das colunas numéricas
print(df.describe())
'''
•🎀-----------------------------------🎀-------------------------------------🎀•
'''
'''
# Explorando os dados.

#Seleção de colunas e linhas.
# Selecionando colunas
# Uma coluna (retorna Series)
print(df['jogo'])
 
# Várias colunas (retorna DataFrame)
print(df[['jogo', 'nota', 'preco']])


# loc (local) - Seleção por rótulo.
# Linha de índice 0, todas as colunas
print(df.loc[0])
 
# Linhas 0 a 2, colunas específicas
print(df.loc[0:2, ['jogo', 'nota']])


# iloc (índice local) - Seleção por posição
# Primeira linha
print(df.iloc[0])
 
# Linhas 0 a 2 (sem incluir 2), colunas 0 e 2
print(df.iloc[0:2, [0, 2]])
 
# Última linha
print(df.iloc[-1])

 
# ATENÇÃO: com loc, o 2 está INCLUSO (diferente do fatiamento normal!)

•🎀-----------------------------------🎀-------------------------------------🎀•
'''


#Exercicios

#ex1

import pandas as pd

conteudo = """jogo,genero,nota,preco,ano,plataforma
The Witcher 3,RPG,93,79.90,2015,PC
Celeste,Plataforma,91,36.99,2018,Multi
Hades,Roguelike,93,46.99,2020,Multi
Stardew Valley,Simulação,89,24.99,2016,Multi
Hollow Knight,Metroidvania,90,27.99,2017,Multi
Elden Ring,RPG,96,199.90,2022,Multi
Undertale,RPG,92,21.99,2015,PC
Cuphead,Plataforma,86,37.99,2017,Multi
Dead Cells,Roguelike,89,49.90,2018,Multi
Terraria,Sandbox,83,17.99,2011,PC
Minecraft,Sandbox,93,119.90,2011,Multi
Disco Elysium,RPG,97,69.90,2019,PC
Portal 2,Puzzle,95,19.99,2011,PC
Ori and the Blind Forest,Metroidvania,88,39.99,2015,Multi
Shovel Knight,Plataforma,90,54.90,2014,Multi"""
 
with open('jogos.csv', 'w', encoding='utf-8') as f:
    f.write(conteudo)

df = pd.read_csv('jogos.csv')
print(df)

#a) Dimensões: (linhas, colunas)
print(df.shape)  # (15, 6)

#b)(use info() ou dtypes)
print(df.info())

#c) média e preço
print(df.describe())

#d) 3 primeiros jogos

print(df.iloc[0:3, [0, 3]])

#2

df['genero'].value_counts()           # Minha previsão: Aparecerá  provavlmente uns 4 gêneros.
df['nota'].max()                       # Minha previsão: Aparecerá como maior nota, provavelmente, o valor de 91.500.
df['preco'].min()                      # Minha previsão: O preço mínimo que deve aparecer será 42.300.
df.loc[5, 'jogo']                      # Minha previsão: Aparecerá os 5 primeiros jogos.
df.iloc[0:3, 1:3]                      # Minha previsão: Aparecerá as três primeiras linhas da tabela com o enfoque nas colunas 1 e 3.
df[['jogo', 'ano']].tail(3)            # Minha previsão: Pegará o valor dos 3 últimos anos e o nome dos jogos respectivos.
df.describe().loc['mean']              # Minha previsão: Aparecerá a média dos valores.
'''
•🎀-----------------------------------🎀-------------------------------------🎀•

'''























