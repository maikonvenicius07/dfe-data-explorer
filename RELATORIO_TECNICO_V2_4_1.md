# DF-e Data Explorer — V2.4.1

**Data:** 04/12/2026 · Auditoria estrutural CT-e modelo 57.  
**Base:** `dfe-data-explorer-main (10).zip`, VERSION `2.4.0-rc.5`, 556 arquivos, HOTFIX anterior incluído.  
**SHA-256 do ZIP de origem:** `f632e04771d7bf96f6c978d1ae1b86f50a04ea55ef9d6976d77e19353a6c0236`.  
**Status:** implementado e testado localmente; validação fiscal integral e publicação remota não realizadas.

## 1. Objetivo e decisões de arquitetura

A auditoria do CT-e não deve misturar o documento de carga, o simplificado, os eventos e os modais. O catálogo original tinha 986 registros e 21 avisos do importador. A projeção anterior já recuperava documentalmente 20 desses vínculos; faltava evidência XSD e uma correção do pai de `vPrestLiq`. O motor existente de NF-e foi generalizado apenas nos parâmetros de entrada, raiz e namespace, mantendo os valores padrão originais. A comparação é feita por seção, cadeia de pais e namespace. Não associa campos apenas pelo nome, nem agrega indiscriminadamente entradas XSD do pacote. Os resultados incluem caminho físico, XPath com prefixo, arquivo/linha, minOccurs/maxOccurs locais, tipos e compositores. A auditoria não resolve todas as restrições herdadas, facetas ou regras de negócio e não certifica um XML de instância.

## 2. Evidências e fontes

- Catálogo CT-e: `public/data/cte/catalogo_atual.json`, extração de 02/12/2026 18:27:31 UTC; SHA-256 `4c94d909b80b4ca4a1212adcbd39ab967050c109e8233aed63f0afe0351f8682`.
- Pacote de referência: Schemas XML CT-e - NT 2026.005 - RTC - SN - v.1.00 (Republicado em 11/11/2026). 49 XSD no arquivo ZIP armazenado; 11 entradas compiladas de forma independente com lxml e inventariadas. A 12ª seção, estorno de apropriação, ficou pendente por falta da entrada específica no pacote.
- SHA-256 dos bytes do ZIP: `9e0610eacbe5d83d61fead11582c3d33a70ce204db9465221b1de6832992424c`. Hash estrutural do monitor (não é o SHA-256 do ZIP): `0e3d687c20719fbaa67595157abd4943aa7b2682f0d086e1184d075893c945af`. Recalculado e conferido com `monitor_xsd.analyze`.
- Fonte: https://moc.sped.fazenda.pr.gov.br/CTe/Leiaute.html
- Pacotes: https://www.cte.fazenda.gov.br/portal/listaConteudo.aspx?tipoConteudo=0xlG1bdBass%3D
- Download de referência: https://www.cte.fazenda.gov.br/portal/exibirArquivo.aspx?conteudo=jLXuXo1j17A=
- Notas Técnicas: https://www.cte.fazenda.gov.br/portal/listaConteudo.aspx?tipoConteudo=Y0nErnoZpsg%3D — consulta de 04/12/2026 identifica publicação da NT 2026.005 v1.01 em 03/12/2026. O pacote disponível na base corresponde à v1.00 republicada em 11/11/2026, não presumir equivalência ou vigência atual. O pacote escolhido é fixo e exige reavaliação quando houver atualização normativa. Não foi feito novo download nem reextração integral do MOC.
- MOC histórico: https://moc.sped.fazenda.pr.gov.br/CTe/HistoricoImplantacao.html

## 3. Resultado verificável

| Indicador | Quantidade |
|---|---:|
| Registros MOC examinados | 986 |
| Caminhos únicos correspondentes | 944 |
| Marcadores de sequência documentais | 13 |
| Wildcards XSD (não são tags físicas literais) | 2 |
| Registros sem correspondência no contexto | 20 |
| Registros com entrada específica indisponível | 7 |
| Elegíveis para comparação como tags/atributos | 971 |
| Correspondência por caminho / elegíveis | 97.22% |
| Caminhos inventariados nas 11 entradas (soma por escopo) | 1030 |
| Caminhos sem representação MOC correspondente na auditoria | 86 |
| Vínculos recuperáveis com evidência | 17 |
| Diferenças locais de ocorrência | 6 |
| CG / CE com compositor choice no contexto XSD | 36 / 22 |

Os 86 caminhos sem representação não são automaticamente omissões do catálogo: incluem wrappers físicos, detalhes da assinatura, diferenças de versões e partes do modal ferroviário. Os limites efetivos dos compositores e as regras de negócio não são deduzidos de cardinalidades locais.

### Seções

| Tabela | Seção | MOC | Correspondentes | XSD (caminhos) | Outros |
|---|---|---:|---:|---:|---:|
| 1 | 2. CT-e de Transporte de Carga — Modelo 57 | 513 | 508 | 533 | 5 |
| 2 | 2.1. CT-e Simplificado — Modelo 57 | 357 | 347 | 372 | 10 |
| 3 | 2.2. Evento de Apropriação do Crédito Presumido — Modelo 57 | 11 | 11 | 11 | 0 |
| 4 | 2.2.1. Evento de Solicitação Estorno do Evento de Apropriação de Crédito Presumido — Modelo 57 | 7 | 0 | 0 | 7 |
| 5 | 2.3. Evento de Tributação do Simples Nacional | 19 | 0 | 19 | 19 |
| 6 | 2.4. Evento de Cancelamento da Tributação do Simples Nacional | 4 | 4 | 4 | 0 |
| 7 | 3.1. Modal Rodoviário | 12 | 12 | 12 | 0 |
| 8 | 3.2. Modal Aéreo | 17 | 17 | 17 | 0 |
| 9 | 3.3. Modal Ferroviário | 5 | 5 | 22 | 0 |
| 10 | 3.4. Modal Aquaviário | 22 | 22 | 22 | 0 |
| 11 | 3.5. Modal Dutoviário | 10 | 9 | 9 | 1 |
| 12 | 3.6. Multimodal | 9 | 9 | 9 | 0 |

## 4. Correções na projeção consultável

Apenas vínculos confirmados dentro da mesma seção e contexto são recuperados. A chave e os campos oficiais originais não são alterados; a coluna Pai continua preservando a indicação documental. O grafo da interface, as consultas e a impressão utilizam a projeção. Dos 17 vínculos com evidência, 16 já eram recuperáveis pela lógica documental anterior, e um novo foi corrigido (`vPrestLiq` do CT-e simplificado: pai físico `det`, não `vPrest`). Os quatro avisos restantes da origem pertencem ao evento SN e não receberam confirmação XSD; eventuais ligações documentais preexistentes não equivalem a validação.

| Tabela | Campo | Caminho confirmado | Arquivo : linha |
|---|---|---|---|
| 1 | nPag | `/CTe/infCte/pgtoVinc/pgto/@nPag` | DFeTiposBasicos_v1.00.xsd:1818 |
| 1 | idTransacao | `/CTe/infCte/pgtoVinc/pgto/@idTransacao` | DFeTiposBasicos_v1.00.xsd:1829 |
| 1 | tpMeioPgto | `/CTe/infCte/pgtoVinc/pgto/tpMeioPgto` | DFeTiposBasicos_v1.00.xsd:1794 |
| 1 | CNPJReceb | `/CTe/infCte/pgtoVinc/pgto/CNPJReceb` | DFeTiposBasicos_v1.00.xsd:1805 |
| 1 | CNPJBasePSP | `/CTe/infCte/pgtoVinc/pgto/CNPJBasePSP` | DFeTiposBasicos_v1.00.xsd:1811 |
| 2 | vPrestLiq | `/CTeSimp/infCte/det/vPrestLiq` | cteTiposBasico_v4.00.xsd:1 |
| 2 | nPag | `/CTeSimp/infCte/pgtoVinc/pgto/@nPag` | DFeTiposBasicos_v1.00.xsd:1818 |
| 2 | idTransacao | `/CTeSimp/infCte/pgtoVinc/pgto/@idTransacao` | DFeTiposBasicos_v1.00.xsd:1829 |
| 2 | tpMeioPgto | `/CTeSimp/infCte/pgtoVinc/pgto/tpMeioPgto` | DFeTiposBasicos_v1.00.xsd:1794 |
| 2 | CNPJReceb | `/CTeSimp/infCte/pgtoVinc/pgto/CNPJReceb` | DFeTiposBasicos_v1.00.xsd:1805 |
| 2 | CNPJBasePSP | `/CTeSimp/infCte/pgtoVinc/pgto/CNPJBasePSP` | DFeTiposBasicos_v1.00.xsd:1811 |
| 3 | descEvento | `/evApropriaCredPres/descEvento` | evApropriaCredPres_v4.00.xsd:12 |
| 3 | vBCCredPres | `/evApropriaCredPres/vBCCredPres` | evApropriaCredPres_v4.00.xsd:24 |
| 3 | cCredPres | `/evApropriaCredPres/cCredPres` | evApropriaCredPres_v4.00.xsd:30 |
| 3 | gIBSCredPres | `/evApropriaCredPres/gIBSCredPres` | evApropriaCredPres_v4.00.xsd:41 |
| 3 | gCBSCredPres | `/evApropriaCredPres/gCBSCredPres` | evApropriaCredPres_v4.00.xsd:60 |
| 3 | xDecPag | `/evApropriaCredPres/xDecPag` | evApropriaCredPres_v4.00.xsd:79 |

Os caminhos físicos usam os prefixos `cte` = `http://www.portalfiscal.inf.br/cte` e `ds` = `http://www.w3.org/2000/09/xmldsig#`. Atributos não qualificados usam `@nome`. Eventos e modais têm raiz própria no arquivo de entrada; não são apresentados como XPath integral de um envelope quando a incorporação se dá por wildcard. A assinatura digital foi localizada no namespace XMLDSig para ambos os modelos.

### Diferenças de cardinalidade local

| Tabela | Campo | MOC | XSD |
|---|---|---|---|
| 1 | refDFeAnt | 0-n | 0-99 |
| 1 | chDFePagAnt | 1-99 | 1-1 |
| 1 | gICMSPrevistoPagtoAntecip | 0-1 | 1-1 |
| 2 | refDFeAnt | 0-n | 0-99 |
| 2 | chDFePagAnt | 1-99 | 1-1 |
| 2 | gICMSPrevistoPagtoAntecip | 0-1 | 1-1 |

Os limites originais do MOC são mantidos. Não confundir uma diferença local com erro fiscal: compositores opcionais e repetitivos podem mudar a obrigatoriedade efetiva.

## 5. Pendências e riscos

- Evento de apropriação de crédito presumido: 11 correspondências. Evento de estorno: sete registros sem entrada XSD específica no pacote fixado.
- Evento de tributação SN: 19 registros sem correspondência confirmada em seu contexto, inclusive divergência da raiz `evTribSN` (MOC) × `evTributacaoSN` (XSD). Não foi aplicada equivalência de nomes; a revisão v1.01 pode alterar o cenário, sem confirmação nesta etapa.
- Modal dutoviário: `dRefPgto` sem correspondência no pacote escolhido. Não excluído da documentação.
- Modal ferroviário: cinco correspondências em 22 caminhos inventariados. Revisar os 17 caminhos restantes e a cobertura do MOC, sem inventar campos.
- Dois wildcards não enumeram a composição física do modal; 13 marcadores mantidos como documentação. Herança de atributos de simpleContent ainda pode exigir revisão.
- CT-e OS e GTV-e possuem catálogos separados; preservados, mas não certificados por esta auditoria de modelo 57. Não houve certificação de vigência, regras de negócio, facetas ou de arquivos de instância.

## 6. Utilização e sincronização

Selecionar CT-e → Central de Atualizações → **Auditoria estrutural MOC × XSD do CT-e (modelo 57)**. A consulta tem pesquisa, filtros de situação, vínculos recuperados, diferenças de ocorrência e CG/CE, evidências e download JSON integral (todas as linhas e inventários). O inspector e o Dicionário passam a receber os XPath comprovados por caminho. A interface principal, seleção e impressão não recebem botões extras. O HTML online e offline incorporam o mesmo resultado, regenerado por `python scripts/prepare_release.py`. O gate verifica a paridade entre HTML online/offline e o SHA do catálogo atual; a aplicação compara metadados e guardas estruturais por chave e desativa a projeção auditada em caso de divergência. Não é uma assinatura criptográfica da origem do MOC. Os dados originais não são editados. A comparação usa o pacote de referência fixado mesmo quando houver catálogos mais novos; o painel identifica a referência, e divergências ficam pendentes. O código é executável também por `python scripts/cte_xsd_audit.py` (JSON em stdout).

## 7. Testes e regressões executados

- 128 testes Python dos comandos do job `tests` em `validar.yml`, 15 suítes JS, verificações de sintaxe e dois scripts Node de auditoria: aprovados localmente. Repetição de seis testes focados após ajuste final: 6/6.
- Teste de cache histórico corrigido para versões estáveis: simula uma tag de cache realmente divergente em vez de usar a mesma versão. Nenhum teste foi removido ou desativado.
- Dez suítes Chromium (nove do workflow anterior + nova): performance, saúde do monitoramento, navegação, seleção estrita, impressão A4/A3, cache PDF, modelos fiel RC3, compacto RC4, visão recolhida RC5 e CT-e. Todos os cenários executados passaram; novo teste CT-e verificou vínculos, filtro, PDF de dois atributos selecionados e rejeição de diagnóstico divergente. O teste RC5 preservou 334 selecionados, 24 visíveis e três referências, PDF de uma página; RC4 reproduziu 334 registros e 42 páginas; regressão estrita preservou 335 autorizados e os modelos anteriores.
- `prepare_release.py` e `release_gate.py`: aprovados; 14 catálogos disponíveis e 10 famílias XSD. NF-e e outros documentos mantidos. A execução local não comprova o resultado do GitHub remoto; não houve alteração de repositório, publicação remota nem impressão física.
- Preservados 190 de 191 arquivos sob data/ e public/data/ byte a byte; apenas `public/data/saude_monitoramento.json` (manifesto derivado) regenerado com a nova versão. Nenhum catálogo, snapshot ou pacote XSD original alterado.

## 8. Arquivos alterados e entrega

ZIP completo e ZIP incremental com caminhos relativos à raiz, sem arquivos temporários e sem substituir catálogos fiscais. O manifesto de SHA-256 foi regenerado a partir dos arquivos entregues, excluindo o próprio manifesto. Arquivos incrementais:

- `.github/workflows/validar.yml`
- `ARQUIVOS_SHA256.txt`
- `CHANGELOG.md`
- `README.md`
- `RELATORIO_TECNICO_V2_4_1.md`
- `VERSION`
- `public/EXPLORADOR_OFFLINE_COMPLETO.html`
- `public/app.js`
- `public/data/saude_monitoramento.json`
- `public/index.html`
- `public/pdf-export.js`
- `scripts/build_offline.py`
- `scripts/cte_xsd_audit.py`
- `scripts/nfe_xsd_audit.py`
- `scripts/release_gate.py`
- `tests/test_browser_cte_audit_v241.py`
- `tests/test_cte_audit_v241.py`
- `tests/test_hotfix_v240rc2.py`

## 9. Instalação

Aplicar somente o incremental sobre o ZIP (10) da RC5 HOTFIX; preservar a estrutura de pastas e efetuar um único commit. Se o monitoramento remoto tiver atualizado os catálogos após o ZIP enviado, regenerar HTML/manifestos a partir desses dados atuais com `python scripts/prepare_release.py` antes de publicar. Conferir a aba Actions e depois testar a Central de Atualizações e a impressão. A próxima versão planejada é V2.4.2 — auditoria do MDF-e, após aprovação; as pendências fiscais CT-e permanecem registradas.
