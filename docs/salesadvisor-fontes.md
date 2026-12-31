# SalesAdvisor: nomes, formatos e fontes

**Conferido em:** 31/12/2026

## O que é entregue

O formato final é **`.txt`**, porque a Cakto e as três IAs do passo a passo aceitam. O comprador recebe um único pacote, `salesadvisor-completo.zip`, na aula 14 do módulo "Comece por aqui":

```
COMECE-AQUI-passo-a-passo.txt
INSTRUCOES.txt
minha-clinica.txt
TESTES.txt
scripts-por-area/salesadvisor-base-<área>.txt   (12 arquivos)
```

Pacote conferido: 71.188 bytes, SHA-256 com início `7cfe65593647`. O painel da Cakto mostra 71,2 KB, enviado em 30/12. O arquivo não foi baixado de volta da Cakto para comparar o conteúdo.

## Conversão de `.md` para `.txt`

- A fonte original é `base-<área>.md`, guardada na pasta de trabalho e no Drive. **Ela foi preservada.**
- A conversão mudou só nome e extensão: `base-<área>.md` virou `salesadvisor-base-<área>.txt`.
- Os 12 pares foram comparados byte a byte e são idênticos.

| Área | Bytes | Início do SHA-256, igual no `.md` e no `.txt` |
|---|---|---|
| biomedicina-estetica | 15.612 | `86910ca41f2b` |
| consultorio-medico | 15.399 | `987b494c7942` |
| estetica-facial | 15.702 | `9e884c45b484` |
| fisioterapia | 15.587 | `3658ce8d1fb5` |
| geral | 15.313 | `32998ca01d1e` |
| lash | 15.591 | `92e1df8c46a9` |
| nails | 15.342 | `03cd93d02e80` |
| nutricao | 15.403 | `2f0ec278adf4` |
| odontologia | 15.671 | `078b94e7b7e3` |
| oftalmologia | 15.499 | `5562c928bfd1` |
| psicologia | 15.440 | `a0ccdb2818d5` |
| quiropraxia | 15.484 | `029defa5e079` |

Para atualizar uma base: edite o `.md`, copie para o `.txt` com o nome novo, refaça o pacote, rode os cinco cenários e só então troque o arquivo na Cakto.

## Coerência dos nomes

| Onde | Nome citado | Situação |
|---|---|---|
| `INSTRUCOES.txt` | `salesadvisor-base-<área>.txt` | Certo |
| `SKILL.md` | `salesadvisor-base-<área>.txt` | Certo |
| Passo a passo do pacote | `salesadvisor-base-<sua área>.txt`, em `scripts-por-area` | Certo |
| `README.md` | Dizia só "em Comece por aqui" | **Corrigido:** as aulas de área têm os PDFs, e a base fica no pacote da aula 14 |
| `instrucoes.md` no Drive | `base-<área>.md` | Desatualizado. Não é entregue |

## Caminho do comprador

| Passo | Situação |
|---|---|
| Abrir "Comece por aqui" | Módulo publicado, 14 aulas |
| Aula 14, SalesAdvisor | Publicada, com o pacote anexado e link para este repositório |
| Extrair e achar a área | Conferido no pacote |
| Receber o acesso depois de pagar | **Não testado.** Depende de compra real |
| Baixar com a conta de comprador | **Não testado.** O painel mostra o anexo, mas isso não prova o download |
| Usar pelo celular | **Atenção:** é um `.zip`. A aula orienta abrir no computador |
