
times = ( 'Palmeiras', 'Flamengo', 'cruzeiro', 'mirassol', 'bahia', 'botafogo', 'fluminence', 'vasco da gama',
          'são paulo', 'bragantino', 'corinthians', 'grêmio', 'ceara', 'internacional', 'atletico mineiro', 'santos',
          'vitoria', 'juventude', 'fortaleza', 'sport recife' )
print(f'lista de times do Brasileirão: {times}')
print('=-'  * 20)
print(f'os 5 primeiros são: {times[0:5]}')
print('=-' * 20)
print(f'os 4 ultimos colocados são: {times[-4:]}')
print('=-' * 20)
print(f'a posição do time do Flamengo esta na {times.index("Flamengo")+1}ª posiçao')