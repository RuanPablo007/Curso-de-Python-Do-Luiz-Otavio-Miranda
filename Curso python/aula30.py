"""
CONSTANTE = "Variáveis" que não vão mudar
Muitas condições no mesmo if (ruim)
    <- Contagem de complexidade (ruim)
"""
velocidade = 70  # velocidade atual do carro
local_carro = 160  # local em que o carro está na estrada

RADAR_1 = 60  # velocidade máxima do radar 1
LOCAL_1 = 100  # local onde o radar 1 está
RADAR_RANGE = 1  # A distância onde o radar pega

vel_pass_carro_radar1 = velocidade > RADAR_1
multa = local_carro >= (LOCAL_1 - RADAR_RANGE) and local_carro <= (LOCAL_1 + RADAR_RANGE)

if vel_pass_carro_radar1:
    print('O velocidade está acima do permitido!!')

if vel_pass_carro_radar1 and multa:
    print('O carro foi multado')

else:
    print('O carro não foi multado!!!')