# Guia da Copinha 2027: ponto de retomada

Última atualização: 31/12/2026. Etapa: piloto, lote 1 (Grupos 8, 15, 21 e 25), lote 2 (Grupos 18, 19, 27 e 31), lote 3 (Grupos 1, 3, 11 e 14), lote 4 (Grupos 4, 5, 13 e 30), lote 5 (Grupos 2, 6, 7 e 12) e lote 6 (Grupos 10, 16, 20 e 32) entregues. Entraram também o novo layout e a aba Sedes.

## Arquivos

- `base-copinha-2027.xlsx` é a fonte de tudo. As abas são ligadas pelo código do clube, como `ponte-preta-sp`.
- `modelo.html` tem o visual. `gerar_guia.py` lê a planilha, confere a integridade e gera `index.html`.
- `index.html` é gerado. Não edite à mão.
- `grupo-NN.pdf` são as impressões dos 25 grupos com ficha. `jogo-017.pdf` e `jogo-041.pdf` são as fichas dos jogos que Ygor narra.
- `modelo-email-assessorias.md` é o pedido de fotos.

## Situação

- Completo para os 32 grupos: composição, cidade-sede, nome do estádio, 192 jogos com data, horário e transmissão, regulamento, chaveamento e campeões.
- Grupo 9 (Franca): fichas pesquisadas. Nenhuma pré-lista nominal foi localizada.
- Lote 1, Grupos 8, 15, 21 e 25: 16 fichas. São Paulo (40 nomes) e Vasco (30) têm pré-lista. O Pinheiro joga com o elenco da Liga de Rosário, ainda sem nomes. Os outros 13 trazem nomes de estudo.
- Grupo 12 mudou de Tietê para Santana de Parnaíba (ge e Comercial de Tietê, 23/12). Em 28/12 entraram novos horários nos Grupos 5, 12 e 32, lidos no minutelab. Falta ver a tabela oficial atualizada.
- Lote 2, Grupos 18, 19, 27 e 31: 16 fichas. O Ceará tem pré-lista de 40 nomes, com cortes não divulgados. O Cruzeiro reúne nomes do sub-17 e do sub-20. O Treze está sem elenco. 
- Batalhão: em 27/12 entraram os 17 relacionados publicados pelo ge. O texto fala em 20, faltam três.
- Lote 3, Grupos 1, 3, 11 e 14: 16 fichas. Bahia e Coritiba reúnem nomes do sub-17 e do sub-20. O Grêmio perdeu os 24 atletas do Gauchão. União ABC e Ji-Paraná estão sem elenco.
- Lote 4, Grupos 4, 5, 13 e 30: 16 fichas. O Botafogo-RJ reúne nomes do sub-17 e do sub-20. O Bragantino perdeu os convocados do Sul-Americano Sub-20. Sem técnico confirmado em Juventude Samas e CSA. Sem goleiro identificado em Olímpia e Capivariano.
- Fortaleza: em 28/12 entraram os 22 relacionados publicados pelo clube.
- Lote 5, Grupos 2, 6, 7 e 12: 16 fichas, sem nenhuma pré-lista localizada. A base do Macapá misturava os times masculino e feminino e foi separada pelos nomes. Sem técnico confirmado em Olímpico e Bangu. Sem goleiro identificado em José Bonifácio, Guarani e Sertãozinho.
- Lote 6, Grupos 10, 16, 20 e 32: 16 fichas. Em 31/12 entraram as listas de Atlético-MG, Grêmio, Botafogo, Portuguesa, União-TO, Rio Branco-ES, Fluminense-PI, Paulistano e Macapá, além de 42 horários e 23 transmissões alterados.
- Aba `Sedes`: população, distância, altitude, aniversário, edições como sede, jogo inaugural, recorde e curiosidades. Curiosidades separadas por ` | `. A contagem vem dos verbetes da Wikipédia de 1984 a 2026, sem 1989, 1992, 1993 e 1994.
- Página: rotas `#jogos`, `#jogo-N`, `#grupo-N`, `#clube-codigo` e `#cidade-EXX`.
- Demais 7 grupos (17, 22, 23, 24, 26, 28 e 29): faltam fichas e elencos.

## Regras combinadas com Ygor

- Fonte principal é a FPF, depois clubes, depois imprensa. Todo dado tem código da aba Fontes, com link e data.
- Nunca preencher de memória. O que não for encontrado vira "a confirmar". Divergências vão para a aba própria.
- `tipo_lista` em Jogadores aceita `pré-lista`, `lista definitiva`, `reforço anunciado` ou `usado no sub-20 em 2026`. Este último não é lista de inscritos. Traz só quem tem idade permitida e cuja última súmula é pelo clube. Troque pela lista real quando ela sair.
- Não procurar fotos de atletas. Usar iniciais até Ygor enviar imagens autorizadas, com crédito.
- Avançar em lotes de quatro grupos, com relatório ao fim de cada um. Em atualizações, mudar só o necessário e registrar na aba Alteracoes.
- Texto em português do Brasil, sem travessão, ênclise, mesóclise ou frases de suspense. Sem tabelas visíveis na página.

## Próximos passos

1. Lote 7, Grupos 17, 22, 23 e 24. Depois 26, 28 e 29.
2. Antes de 2 e 3 de janeiro, buscar de novo as listas dos Grupos 9 e 21, que Ygor narra.
3. Pedir a Ygor a tabela atualizada da FPF, com as mudanças dos Grupos 5, 12 e 32.
4. Em 2 e 3 de janeiro, trocar os elencos pelas listas definitivas.

## Acesso às fontes

O site da FPF e o do Atlético recusam leitura automática. Ygor baixa da FPF e envia. Tabela e regulamento foram enviados por ele em 24/12/2026. O minutelab tem página por clube com súmulas de 2026, mas não há página do União-TO.
