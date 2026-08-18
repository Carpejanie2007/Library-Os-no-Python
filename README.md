# Library-Os-no-Python
Organizador de Arquivos por Ano

Projeto de estudo da biblioteca os do Python. O script organiza arquivos .txt em subpastas de acordo com o ano indicado no nome do arquivo.

Como funciona:

Os arquivos seguem o padrão mês + ano (ex: jan22.txt, fev23.txt). O script:

Lista os arquivos da pasta de origem com os.listdir().
Verifica os dois últimos caracteres do nome de cada arquivo para identificar o ano.
Move o arquivo para a subpasta correspondente (22 ou 23) com os.rename().
Estrutura do projeto
Automação

Python/

├── arquivos/

│   ├── 22/

│   ├── 23/

│   └── (arquivos .txt soltos)

└── main.py
