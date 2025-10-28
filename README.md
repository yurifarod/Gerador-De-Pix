# PyPix Copia e Cola Generator

### Como funciona?

[![pypi](https://img.shields.io/pypi/v/pypix.svg)](https://pypi.org/project/pypix/)
[![Build Status](https://travis-ci.com/dyohan9/python-pix.svg?branch=master)](https://travis-ci.com/dyohan9/python-pix)
[![Python Version](https://img.shields.io/badge/python-3.9%20%7C%203.10%20%7C%203.11%20%7C%203.12%20%7C%203.13-blue.svg)](https://www.python.org/)


Com uso da biblioteca instalável através de `pip install pypix` (https://pypi.org/project/pypix/). O intuito é facilitar a geração de códigos (QRCodes) PIX, seguindo as normativas do Banco Central, para o PIX Copia e Cola.

### O que este código faz especificamente?

O código está pronto para processamento com qualquer das versões do Python listados acima (3.9 à 3.13), faz a instalação automática das libs necessárias e pode ser usado sem a necessidade de saber programar. Para isto é necessário seguir o padrão estipulado para entrada de dados existentes no arquivo `files/dados_pagamento.csv`, UTF-8, com aspas delimitando os campos e `;` os separando.

Poderão ser usadas chaves do tipo:

1. CPF/CNPJ (apenas dígitos, incluir 0 à esquerda)
2. Telefone celular (formato internacional, +5511999999999)
3. E-mail (formato usual)
4. EVP (chave aleatória, um UUID)
5. O nome do recebedor deverá ter até 25 caracteres
6. O campo "descrição" deverá ter no máximo 70 caracteres

Evite o uso de símbolos e caracteres especiais!