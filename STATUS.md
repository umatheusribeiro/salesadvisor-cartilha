# Status da Cartilha Comercial

**Verificado em:** 31/12/2026. Vale para esta data. Se um arquivo mudar, a linha dele precisa ser conferida de novo.

Este documento é de controle interno do projeto. Quem comprou deve seguir o [README](README.md).

## O que cada palavra quer dizer

| Estado | Só é marcado quando |
|---|---|
| Pronto para revisão | O arquivo existe, abre e está completo |
| Aprovado | Matheus aprovou por escrito. Ordem para montar não conta como aprovação de texto ou arte |
| Implementado | Está montado no lugar em que vai funcionar |
| Testado | Existe registro com data, esperado e observado |
| Publicado | Um comprador ou visitante consegue ver hoje |

"Publicado" não quer dizer "aprovado" nem "testado". Há itens no ar que ainda têm pendência.

## Estado por componente

| Componente | Pronto para revisão | Aprovado | Implementado | Testado | Publicado | Evidência |
|---|---|---|---|---|---|---|
| Página de vendas | Sim | Sim, Matheus mandou publicar | Sim | Parcial: abre e leva ao checkout | Sim | ignislab.com.br/cartilha-comercial, 31/12 |
| Checkout da Cartilha, R$ 47 | Sim | Sim | Sim | Parcial: abre e soma certo. Sem compra real | Sim | Total no Pix R$ 47,99, com R$ 0,99 de taxa, 31/12 |
| Cartilha em PDF, 12 áreas | Sim | Formato PDF: sim. Conteúdo por área: sem revisão profissional | Sim, 12 aulas com 2 PDFs cada | Parcial: anexos vistos no painel | Sim | Painel da Cakto, 31/12 |
| Planilha de atendimento | Sim | Sem registro | Sim, aula 13 | Não no Excel nem no Google Planilhas | Sim | Painel da Cakto, 31/12 |
| SalesAdvisor | Sim | Formato de kit: sim | Sim, aula 14 | Sim no Claude. Não no ChatGPT nem no Gemini | Sim | Relatório de testes do SalesAdvisor |
| Bump Reativação RFM, 6 nichos | Sim | Sem registro para prévia, textos e capa | Sim, 6 aulas | Parcial: LibreOffice e integridade | Sim | Painel e relatório de testes |
| Bump Controle Comercial, 6 nichos | Sim | Sem registro para prévia, textos e capa | Sim, 6 aulas | Parcial: LibreOffice e integridade | Sim | Painel e relatório de testes |
| Combo dos dois bumps, 6 nichos | Sim | Sem registro | Sim, 6 aulas | Parcial: integridade | Sim | Painel e relatório de testes |
| Marca d'água com dados do comprador | Sim, recurso da Cakto | Não | Não: a opção existe e está desligada | Não | Não | Painel da Cakto, Proteção de Conteúdo, 31/12 |
| Criativos da rodada 2 | Sim, 25 arquivos | Não | Não | Não | Não | Índice de criativos |
| Campanha | Não se aplica | Não | Não | Não | Não | Nada foi ativado |

## Bloqueios para lançar

| # | Bloqueio | Por que trava | Responsável | Próximo passo |
|---|---|---|---|---|
| B1 | Nicho do comprador | **Resolvido em 31/12.** Matheus decidiu manter os 6 nichos e tirar "exclusiva". Guias, planilhas, capas e os 18 pacotes foram trocados na Cakto | — | — |
| B2 | Marca d'água | A Cakto tem o recurso, mas ele está desligado. Vale para PDF da área de membros. Não há prova de que marque PDF dentro de `.zip` | Matheus | Autorizar ligar e escolher os dados exibidos |
| B3 | Combo + individual | **Decidido em 31/12.** A escolha é de quem compra, e o texto do checkout avisa. Falta a regra de reembolso dos bumps | Matheus | Definir o reembolso dos bumps |
| B4 | Preços dos bumps | **Resolvido em 31/12.** Matheus confirmou R$ 27,90 cada um e R$ 37,90 o combo | — | — |
| B5 | Compra real | Ninguém comprou para provar e-mail, acesso e download | Matheus | Fazer uma compra de teste no Pix |
| B6 | Revisão por nicho | Nenhuma revisão profissional documentada | Matheus indica quem revisa | Preencher `docs/conformidade.md` |
| B7 | Validação jurídica | LGPD e publicidade de cada conselho sem parecer | Matheus indica o jurídico | Preencher `docs/conformidade.md` |
| B8 | Excel e Google Planilhas | Planilhas só foram recalculadas no LibreOffice | Quem tiver acesso aos dois | Seguir o checklist de planilhas |
| B9 | Aplicativo nos criativos | O 10 diz "em PDF e no aplicativo", e os 05 e 14 mostram o aplicativo. A entrega atual é só em PDF | Matheus | Corrigir as peças ou decidir entregar o aplicativo |
| B10 | Cópia do Drive | Tem versões antigas dos pacotes e está sem os `.txt` finais. O compartilhamento também precisa de revisão | Matheus, dono da pasta | Restringir o acesso e depois atualizar os arquivos |

O produto já está à venda enquanto B2 e B5 a B8 continuam abertos. Manter ou pausar é decisão do Matheus.

## Onde está cada detalhe

Os quatro PRs são independentes. Cada arquivo abaixo passa a existir quando o PR dele for aceito.

| Arquivo | Conteúdo | PR |
|---|---|---|
| `docs/inventario.md` | Repositório, Drive e Cakto comparados | 1 |
| `docs/O-QUE-FALTA.md` | Checklist antigo reconciliado | 1 |
| `docs/salesadvisor-fontes.md` | Nomes, formatos e conversão das bases | 2 |
| `docs/entrega-e-checkout.md` | Opções e decisões abertas | 2 |
| `docs/testes/` | Relatórios e checklists de teste | 3 |
| `docs/conformidade.md` | Revisão por nicho e jurídico | 3 |
| `docs/criativos.md` | Índice dos criativos | 4 |
| `docs/pre-lancamento.md` | Checklist final | 4 |
