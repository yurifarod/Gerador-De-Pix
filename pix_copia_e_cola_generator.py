#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import subprocess

def install(package):
    subprocess.check_call([sys.executable, "-m", "pip", "install", package])

install('pandas')
install('pypix')


"""
Seguindo diretrizes da biblioteca!
Tipos de Chave Pix: Pode ser CPF/CNPJ (apenas dígitos), telefone celular (formato internacional),
e-mail (formato usual) ou EVP (chave aleatória, um UUID). O CPF no exemplo (11223344556)
tem 11 dígitos, por isso o tamanho 11

Evite uso de caracteres especiais e descrições longas!
"""
import pandas as pd
from pypix import Pix

def retorna_chave_pix(chave, valor, funcionario, cidade, descricao):
    pix = Pix()
    pix.set_amount(valor)
    pix.set_pixkey(chave)
    pix.set_merchant_name(funcionario)
    pix.set_merchant_city(cidade)
    pix.set_description(descricao)
    pix.set_txid("1")
    
    return pix

df = pd.read_csv('files/dados_pagamento.csv', sep=';', dtype=str, quotechar='"')

saida = [["Funcionario","Valor", "Descricao" ,"Chave_de_Pagamento"]]

count = 0
for i in df.values:
    chave = i[0]
    valor = i[1]
    funcionario = i[3]
    cidade = i[4]
    descricao = i[2]
    
    pix = retorna_chave_pix(chave, valor, funcionario, cidade, descricao)
    
    """Função principal"""
    
    saida.append([funcionario, valor, descricao, pix])
    
    count += 1

output_file = "files/chaves_de_pagamento.csv"
saida = pd.DataFrame(saida)
new_header = saida.iloc[0]
saida = saida[1:]
saida.columns = new_header

saida.to_csv(output_file, index=False, sep=';', quotechar='"')