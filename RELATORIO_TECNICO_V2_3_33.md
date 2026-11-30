# DF-e DATA EXPLORER — V2.3.33-beta.1

## 1. Objetivo e base
Correção da hierarquia NF-e/NFC-e da V2.3.32. O PDF anterior de 154 páginas e o catálogo importado em 25/11/2026 (NT 2026.008 v.1.01, 1.173 linhas) evidenciaram registros órfãos e identificadores oficiais não exclusivos. O objetivo é corrigir a projeção documental sem inventar a estrutura de um XML e sem substituir os dados oficiais existentes no GitHub.

## 2. Diagnóstico e resultado na base disponível
- A resolução antiga só aceitava um pai com ID globalmente único. A nova resolução usa a ocorrência no ramo documental, com chaves internas de pai explícitas e verificação de ciclos. O mesmo grafo alimenta seleção, diagrama, MOC, árvore e impressão. A ordem original do manual é preservada; quando não existe uma ocorrência compatível, o pai permanece pendente.
- A expressão regular do importador rejeitava ordens como `192.w`, `245.59.0`, `245.50.1`. Foram recuperadas 22 linhas verificadas no MOC (em particular ICMS20, ICMS30, ICMS60, ICMSSN201, ICMSSN202, ICMSSN500, ICMSSN900). As recuperações são inseridas na projeção somente para a referência técnica indicada, somente se a linha não estiver presente e se a âncora for inequívoca. A nova importação aceita os formatos de ordem alfanuméricos e múltiplos pontos.
- Quatro registros duplicados foram excluídos apenas na projeção da referência auditada: Y01 da tabela exemplificativa posterior à assinatura, e três registros IS (UB01, UB02, UB03) repetidos identicamente na tabela VA. Preservados o conteúdo original e o histórico. O importador agora exclui o exemplo de cobrança conhecido; a proteção de atualização admite exclusivamente essa exclusão documentada.
- Contagem da base: 1.173 registros originais + 22 recuperados - 4 duplicações = 1.191 registros projetados. Dois ramos com pai estrutural não resolvido; cinco registros com aviso direto de vínculo, incluindo os dois ramos. O restante não constitui certificação de conformidade integral com o XSD. Descendentes de vínculos incertos não recebem XPath confirmado.
- Normalização pontual de referências I/l (`I05b`/`l05b`, `I11a`/`l11a`), `R031.`/`R03.1`, `N23.1 N` e `N10.f`. Sufixo editorial ` -` no ID das sequências é desconsiderado apenas na resolução, sem alterar o identificador exibido.
- Sequências documentais, inclusive grafias `x-` e `- x -`, não são tags; não recebem XPath próprio e são omitidas do caminho indicativo dos filhos. A regra de controle RC também não recebe XPath. Os dois grupos monofásicos UB84 são preservados e identificados como versões anterior e reformulada, conforme divisão do MOC; não foram mesclados. A coluna Pai continua apresentando o valor da fonte. O inspetor mostra o pai resolvido e a evidência.

## 3. Pendências que exigem validação do XSD
| ID/campo | Pai MOC | Tratamento |
|---|---|---|
| UB109 `gCredPresIBSZFM` | UB14a | UB14a é elemento escalar `indDoacao`, não um grupo. Mantido como ramo pendente, sem inventar pai. |
| VA05 `obsFisco` | VA01 | VA01 não está presente no catálogo consultado; mantido como ramo pendente. |
| UB90 `gIBSMonoAdValorem` | UB90 | Autorreferência. Projeção provisória sob UB85, análoga à estrutura IBS ad rem; caminho não confirmado. |
| N26b `vICMSSubstituto` (245.20b) | N25.1 | Projeção provisória sob N10b (ICMSST), pelos campos adjacentes, evitando vínculo a outra modalidade. XPath não confirmado. |
| ZZ01 `Signature` | A01 | Pai documental preservado, posição XML precisa de conferência no XSD; XPath não confirmado. |

Não se classificam UB109 ou VA05 como raízes XML válidas. A coluna Pai oficial é preservada e o aviso é apresentado no MOC e na impressão. Os caminhos calculados dos demais elementos também são indicativos do MOC; não são certificados pelo esquema.

## 4. Fontes consultadas
- https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html — NT 2026.008 v.1.01, seção 1, grupos I, N02, N04, N05, N08, N10, N10b, N10e, N10f, N10g, N10h, R, UB, VA, Y, ZZ; verificação pontual das 22 linhas recuperadas e divergências de referências. A seção de orientações contém exemplo de cobrança depois do leiaute.
- PDF DFE_NFE_MOC_V2_3_31_A4_landscape.pdf: cabeçalho V2.3.32, 154 páginas; diagnóstico anterior, inclusive CEST/pFCP deslocados na página 126, UB90 como raiz na página 147.
- Snapshot bruto `data/snapshots/2026-11-25T20-30-08+00-00-80b0f86e15.json`, catálogo atual e código da V2.3.32.
- O acesso HTTP ao HTML bruto no ambiente de execução falhou por DNS (curl código 6); a consulta textual pública foi possível. Não houve importação integral de uma nova cópia do HTML, validação XSD completa nem confirmação de publicação remota.

## 5. Arquivos e mecanismos
- `public/diagram-state.js`: projeção de reparo restrita, resolver contextual, `parentKey`, caminhos e marcadores.
- `public/selection.js`: respeita pai explícito inclusive quando nulo, sem tentar resolver novamente por ID repetido.
- `public/app.js`: integra grafo, ancestrais, seleção, relatórios, avisos, inspetor e pesquisa. Mantido fluxo simplificado e remoção de Recolher menu. `public/index.html`, `public/pdf-export.js` e `public/EXPLORADOR_OFFLINE_COMPLETO.html`: versão 2.3.33; HTML offline reconstruído pelo script oficial.
- `scripts/catalog_core.py`, `scripts/monitor.py`, `scripts/monitor_documents.py`: ampliação da leitura de numeração e preservação de chaves antigas por identidade documental (ID, ordem, pai, tag). Quando a quantidade de ocorrências idênticas muda ou a identidade não pode ser conciliada, não reutiliza chave antiga para outro campo; a proteção de remoções continua ativa. Se ordem, IDs ou contextos mudarem em futura NT, seleções salvas antigas precisam de revisão. Chaves das 22 linhas recuperadas seguem a mesma convenção usada pela nova importação.
- `scripts/audit_nfe_hierarchy.js`: auditoria do catálogo corrente, verifica paridade de grafo, ciclos, chaves e caminhos indevidos; lista pendências. Não substitui o XSD nem impede todas as ambiguidades semânticas.
- `tests/test_nfe_hierarchy_v2333.js`, `tests/test_nfe_import_v2333.py`, `tests/test_browser_nfe_v2333.py`: regressões específicas.
- `.github/workflows/validar.yml` e `importar_documentos.yml`: novos testes na validação e diagnóstico JSON de hierarquia na coleta, antes do commit. Mantido cron, monitor XSD e rotina de publicação existente. `VERSION`, `CHANGELOG.md`, `README.md`, `ARQUIVOS_SHA256.txt` e este relatório atualizados.

## 6. Testes efetivamente executados
- 69 testes Python aprovados (67 anteriores + 2 novos). A nova importação foi exercitada em HTML sintético com as ordens antes descartadas e o exemplo posterior à assinatura, além de inserção de ID repetido sem remapear chave existente. Não foi testada a coleta remota integral com o HTML real.
- Quatro suítes JavaScript anteriores aprovadas, mais a nova auditoria do snapshot real (1.191 registros projetados, sem ciclos, igualdade de relações nas duas estruturas, FCP corretamente isolado por modalidade, 2 ramos pendentes, 5 avisos). Sintaxe JS conferida por Node. Auditoria do catálogo corrente concluída.
- Chromium: nova seleção de 5 elementos (pFCP em ICMS00 e ICMS20, fat, obsFisco, gIBSMonoAdValorem), verificação de seleção e aviso no MOC, PDFs reais MOC (2 páginas), diagrama (5 páginas) e ambos (7 páginas); texto conferido por PyMuPDF, V2.3.33 presente, sem erros JavaScript.
- Regressão do teste de navegador da V2.3.31 com a expectativa de versão ajustada em memória: NF-e e todos os outros 13 catálogos, seleção independente, expansão/recolhimento, desktop e mobile, PDFs nos três formatos, sem erros JS. A alteração em memória não substitui o teste histórico. Preparação estática da versão executada.
- Não foram executadas nova auditoria visual do PDF integral de todos os 1.191 registros, impressão física, suíte histórica completa de navegador, coleta remota de MOC/XSD, nem publicação real.

## 7. Instalação e próximos passos
1. Usar o ZIP incremental somente sobre V2.3.32. Preservar pastas, especialmente `.github/workflows`. O incremental não contém arquivos brutos de catálogo, históricos ou snapshots; não sobrescreve dados fiscais atualizados no GitHub. O completo é uma cópia da base disponível localmente, não substitui dados remotamente atualizados.
2. Em Settings > Pages, manter Source = GitHub Actions, conforme o hotfix anterior. Acompanhar a validação e a publicação; conferir V2.3.33 no rodapé do PDF. Ctrl+F5.
3. Testar ICMS00 e ICMS20 selecionando `pFCP` e `vFCP`; selecionar cobrança e os campos antes deslocados. Conferir a indicação dos ramos pendentes.
4. Actions > Importar leiautes de todos os DF-e > Run workflow > main > nfe (ou all se desejar rodar também monitor XSD). Conferir artefato cobertura-documentos e o arquivo auditoria-nfe.json. A proteção de exclusões pode exigir revisão da nova captura; se houver erro, preservar a base anterior e examinar o diagnóstico antes de aceitar atualização.
5. Prioridade seguinte: disponibilizar o pacote XSD oficial da NF-e aplicável à NT e a vigência pretendida, validar estrutura XML, escolhas, cardinalidades e os cinco avisos. Validar também a completude integral do novo catálogo após coleta. Não usar a projeção indicativa como contrato definitivo de extração Oracle até essa validação.
