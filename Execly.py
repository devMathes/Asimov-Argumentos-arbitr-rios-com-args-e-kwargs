def exibe_argumentos(*args, **kwargs):
    print(f'Argumentos passados sem palavra chave {args}')
    print(f'Argumentos passados com palavra chave {kwargs}')

valores = [1, 2, 4]
dic = {
    'nome': 'Juliano',
    'idade': '30',
    'senha': 'None',
    'filtro': 'None',
}

dic['senha'] = pegar_senha()
dic['filtro'] = ...

exibe_argumentos(**dic)


