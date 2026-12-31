# Relatório de testes dos entregáveis

A parte 1 é o relatório original, sem mudança de resultado. A parte 2 é o que foi feito em 31/12/2026. **Este relatório trata dos arquivos. Ele não prova a experiência de quem compra.**

## Parte 1. Relatório original, 23/12/2026

| Teste | Resultado |
|---|---|
| Recálculo das 24 planilhas no LibreOffice 26.8 | 0 erro de fórmula |
| Conta independente em Python × planilha, 50 registros em 12 arquivos | 5.670 comparações, 0 divergência |
| Filtro de período do Painel com recorte menor (fisioterapia) | 452 comparações, 0 divergência |
| Opt-out novo, com telefone em formato diferente do cadastro (oftalmologia) | Bloqueado; 493 comparações, 0 divergência |
| Mistura de vocabulário entre nichos, 12 PDFs e 24 planilhas | Nenhuma encontrada |
| Promessa de resultado (busca por termos em 2 nichos) | Só aparecem os avisos de que não há promessa |

**Casos difíceis no RFM:** limite exato de nota, telefone com +55 e sem formatação, telefone sem DDD, número duplicado, data vazia, sem relação prévia, opt-out por três caminhos (coluna, Supressão e resposta na aba Ondas).

**Casos difíceis no Controle:** lead sem resposta, follow-up atrasado e de hoje, confirmação pendente, falta sem nova data, status desatualizado, lead perdido que mantém a etapa, pedido para parar.

**Não testado em 23/12:** Microsoft Excel, Google Planilhas, entrega pela Cakto, troca automática da marca d'água e uso por clínicas reais.

## Parte 2. Rodada de 31/12/2026

Os guias em PDF e DOCX mudaram em 30/12, depois do relatório original. Por isso as buscas de texto foram refeitas nos arquivos atuais.

| Teste | Resultado | Limite |
|---|---|---|
| Integridade dos 18 pacotes | 18 certos: CRC, lista de arquivos e SHA-256 iguais aos arquivos abertos | Confere a cópia local, não o download do comprador |
| Conferência com erro proposital | O script acusou o pacote removido e o arquivo alterado | — |
| Valores de erro salvos nas 24 planilhas | 0 célula com `#REF!`, `#N/D`, `#NOME?` e similares | Lê o último cálculo salvo. **Não recalcula** |
| Vocabulário de outro nicho, 12 guias e 24 planilhas | Nenhum encontrado | Busca por termos de 4 nichos. Não substitui leitura |
| Termos de promessa, 12 guias e 24 PDFs da Cartilha | Lidos no contexto: avisos, orientações para não prometer e usos comuns, como "garantir a segunda visita" | Busca por termos |
| Marca d'água e placeholder, 36 PDFs | 0 ocorrência de "CPF" e 0 placeholder. Saem sem marca | Busca no texto do PDF |
| SalesAdvisor, cinco cenários | Ver [relatório próprio](salesadvisor-2026-12-31.md) | Só no Claude |

O recálculo no LibreOffice **não foi repetido**: o programa não estava disponível. As 24 planilhas atuais têm o mesmo tamanho das de 23/12, o que indica, mas não prova, que não mudaram.

### Pacotes dos bumps

Conteúdo esperado de cada pacote individual, 5 arquivos:

| Reativação RFM | Controle Comercial |
|---|---|
| `LEIA-ME.txt` | `LEIA-ME.txt` |
| `guia-reativacao-rfm.pdf`, 8 páginas | `guia-controle-comercial.pdf`, 6 páginas |
| `guia-reativacao-rfm-editavel.docx` | `guia-controle-comercial-editavel.docx` |
| `planilha-reativacao-rfm.xlsx`, em branco | `planilha-controle-comercial.xlsx`, em branco |
| `TESTE-planilha-reativacao-rfm.xlsx`, dados fictícios | `TESTE-planilha-controle-comercial.xlsx`, dados fictícios |

O combo tem 10 arquivos: os dois conjuntos, nas pastas `bump-1-reativacao-rfm/` e `bump-2-controle-comercial/`.

Início do SHA-256 de cada pacote:

| Nicho | RFM | Controle | Combo |
|---|---|---|---|
| consulta-particular | `802206795cae` | `e111214246f0` | `59428ec437e7` |
| estetica-facial | `4c8ac46a6c5d` | `684b691a7cc5` | `79952ff172e5` |
| fisioterapia-dor | `50fd098e574d` | `6a8e929ad6dc` | `3e1f7156bfca` |
| generico-saude-estetica | `c92d631d4bdb` | `dc353b16fd32` | `cbe42b155103` |
| odontologia-implante | `a44d4ac26c4b` | `d141ae138e34` | `34c4d0548492` |
| oftalmologia | `f4a6d476f447` | `f9965fc610c1` | `19e700d2e329` |

Para repetir: `python3 testes/conferir_pacotes.py "<pasta 2-ORDER-BUMPS>"`.

## O que este relatório não comprova

- Entrega pela Cakto depois do pagamento: e-mail, acesso e download
- Marca d'água automática com nome e CPF
- Uso por clínicas reais
- Compatibilidade com Excel e Google Planilhas
- Revisão clínica ou jurídica. **Nenhuma foi feita ou documentada**
