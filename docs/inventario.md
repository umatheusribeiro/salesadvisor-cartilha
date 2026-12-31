# Inventário

**Conferido em:** 31/12/2026. Comparação entre este repositório, a pasta `Cartilha_Comercial` do Drive, os arquivos finais do projeto e o painel da Cakto.

Este repositório é público. Por isso não há links nem códigos do Drive aqui: a pasta guarda material pago. Os itens são identificados por caminho e nome.

## Resumo

- **Drive:** 398 arquivos listados, contando arquivos de sistema.
- **Versão que vale:** os arquivos finais de 30/12, que foram enviados à Cakto.
- **O Drive está atrás:** a pasta `ENTREGÁVEIS` é de 23/12. Os 18 pacotes dos bumps têm tamanho diferente dos finais, e faltam os `.txt` do SalesAdvisor.
- **Critério:** Drive × final foi comparado por nome e tamanho em bytes. Tamanho igual é indício, não prova de conteúdo idêntico. Entre os arquivos finais, a comparação foi por SHA-256.

## Entregáveis

| Item | Drive | Versão final | Cakto | Situação |
|---|---|---|---|---|
| Cartilha completa, 12 áreas | PDFs de 23/12, tamanho diferente | 12 PDFs de 30/12 | 1 por aula, aulas 1 a 12 | Pronto. Depende de revisão profissional |
| Folhas de bolso, 12 áreas | PDFs de 23/12, tamanho diferente | 12 PDFs de 30/12 | 1 por aula, aulas 1 a 12 | Pronto. Depende de revisão profissional |
| PDFs por módulo | 9 por área | Não fazem parte da pasta de envio | Módulos 03 a 08: aula só com texto, que manda usar a Cartilha completa. 01 e 02 não foram lidos | Não são entregues. Decidir se devem ser |
| Planilha de atendimento | Mesmo tamanho | `planilha-de-atendimento.xlsx` | Aula 13 | Pronto. Falta teste no Excel e no Google Planilhas |
| Bases do SalesAdvisor | 12 em `.md` | 12 em `.txt`, mesmo conteúdo | Dentro do pacote da aula 14 | Pronto |
| Pacote do SalesAdvisor | Não está | `salesadvisor-completo.zip`, 16 arquivos | Aula 14, 71,2 KB | Pronto. Testado no Claude |
| Reativação RFM | 6 pacotes de 23/12 | 6 pacotes de 30/12 | 6 aulas | Pronto. Depende de aprovação |
| Controle Comercial | 6 pacotes de 23/12 | 6 pacotes de 30/12 | 6 aulas | Pronto. Depende de aprovação |
| Combo | 6 pacotes de 23/12 | 6 pacotes de 30/12 | 6 aulas | Pronto. Depende de aprovação |
| Aplicativo da Cartilha | Pasta `app` | Existe em arquivo | Não é entregue | Não implementado. A entrega decidida é em PDF |

O que mudou nos bumps entre 23/12 e 30/12: guias em PDF e DOCX, e o LEIA-ME de parte dos nichos. As 24 planilhas têm o mesmo tamanho nas duas versões.

## Prévias e apoio

| Item | Onde | Situação |
|---|---|---|
| Prévia visual dos bumps | Drive, `bumps/previa` | Prévia. Sem registro de aprovação |
| Capas dos bumps | Drive, `bumps/capas` e `capas da area de membros` | Há mais de uma versão. Sem registro de qual foi aprovada |
| Imagens do checkout | Drive, `checkout` | Pronto. Sem registro de aprovação |
| Textos de aulas, e-mails e suporte | Drive, `cartilha-v4/area-de-membros` | Rascunho. Ainda têm campos `{{...}}` e citam o aplicativo |
| `LEIA-ME.md` da v4 | Drive, `cartilha-v4` | Desatualizado: a lista "Falta antes de vender" é anterior à Cakto |
| Design system, mockups e motions | Drive, pastas `00`, `01`, `04` e `05` | Referência de trabalho |
| Criativos | Drive, pastas `02`, `03` e `CRIATIVOS ROUND-2` | Existem. Nenhuma aprovação registrada |

## Repositório

| Arquivo | Papel | Situação |
|---|---|---|
| `INSTRUCOES.txt` | O que o comprador cola na IA | Igual ao do pacote entregue |
| `minha-clinica.txt` | Ficha para preencher | Igual ao do pacote entregue |
| `TESTES.txt` | Cinco perguntas de conferência | Igual ao do pacote entregue |
| `skill/salesadvisor/SKILL.md` | Mesmas instruções, como skill do Claude | Corpo igual ao de `INSTRUCOES.txt` |
| `README.md` | Passo a passo do comprador | O PR 2 corrige onde achar a base |

As bases por área são conteúdo pago e ficam fora deste repositório de propósito.
