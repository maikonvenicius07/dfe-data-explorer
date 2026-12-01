# DF-e Data Explorer — V2.3.41-beta.1

## Escopo e base
Fase 1, separação MOC × XML. Base: ZIP completo V2.3.40 entregue anteriormente. O MOC NF-e/NFC-e (https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html) descreve sequências `-x-`, atributos e grupos de escolha; a página Visão Geral (https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/VisaoGeral.html) descreve as classificações e o papel dos esquemas. A referência do catálogo local permanece NT 2026.008 v.1.01. Não foi obtido o ZIP XSD oficial 010h v.1.03; nenhum caminho é certificado nesta versão.

## Implementação
- `physicalProjection` em `public/diagram-state.js` gera uma projeção independente, indexada pelas mesmas chaves estáveis. Preserva o pai e nível documentais; determina pai físico candidato ignorando marcadores de sequência, sem transformar `-x-` ou RC em tags. Preserva as chaves das sequências atravessadas, para futura validação de suas restrições. Não modifica o catálogo nem o grafo documental.
- Atributos A/ID possuem proprietário e nível do proprietário, sem profundidade de elemento filho; o caminho indicativo usa `@`. Raiz NFe identificada pelo ID ROOT e nome. Ramos desconectados, ciclos ou ancestrais inadequados não ganham caminho artificial. Complementos NT, vínculos provisórios e variantes recebem indicação de revisão; nenhuma cardinalidade ou escolha é inferida como definitiva.
- Consulta comparativa no menu recolhível Diagrama XML > Opções avançadas > Comparar hierarquia MOC × XML (indicativa). Pesquisa, categorias, 100 resultados por consulta (refine a pesquisa) e download JSON de toda a projeção. Consulta é somente leitura, não altera seleção nem expansão. Exibição aplicada à NF-e/NFC-e nesta etapa.
- Ficha técnica e colunas opcionais do dicionário exibem categoria, pai e nível XML indicativos, caminho candidato e situação. Tooltip do diagrama e rótulo de nível do MOC esclarecem a natureza documental. PDF integrado esclarece N0/N1… documentais; nas caixas de impressão, sequências, controles e atributos têm indicação explícita. O diagrama principal continua documental; a projeção física está disponível como consulta técnica tabular/JSON, não como segundo diagrama gráfico nem XML de instância.
- Preserva a seleção única, navegação, expansão, impressão estrita e o histórico. Atualiza versão de assets, PDF, auditor e diagnóstico; recompila HTML offline. Auditor de XSD permanece sem pacote compatível. Nenhuma nova dependência.

## Indicadores verificáveis da NF-e/NFC-e
| Indicador | Total |
|---|---:|
| Registros brutos originais | 1201 |
| Projeção consultável | 1192 |
| Históricos preservados | 10 |
| Raiz | 1 |
| Grupos | 184 |
| Elementos | 932 |
| Atributos | 10 |
| Sequências MOC | 64 |
| Controle MOC | 1 |
| Caminhos indicativos MOC, sem certificação | 1029 |
| Candidatos com revisão pendente | 95 |
| Registros sem caminho resolvido | 3 |
| Somente documentais | 65 |
| Comparados com XSD real | 0 de 1127 elegíveis |

As categorias e situações são duas partições distintas dos mesmos 1192 registros, não somas cumulativas. Os 95 candidatos incluem os ramos de variantes e complementos que exigem confirmação de vigência; não significam 95 erros. Exemplo comprovado no grafo documental: N17b de ICMS20 tem pai documental N17.1 (-x-), nível N7; na projeção indicativa tem pai ICMS20, nível N6, caminho /NFe/infNFe/det/imposto/ICMS/ICMS20/pFCP. No ICMS90, duas sequências são ignoradas para o caminho candidato. A02 versao é atributo de infNFe, nível do proprietário N1, não tag filha.

## Testes efetivamente executados
- 86 testes Python especificados no workflow validar.yml (todos aprovados); 8 suítes JavaScript do mesmo workflow, incluindo a nova suíte de projeção; auditoria do grafo sem falhas; verificação de sintaxe.
- Novo teste Chromium offline: pesquisa pFCP, filtro 64 sequências, exportação 1192 linhas, seleção exclusiva de pFCP de ICMS20, MOC e prévia com uma linha, PDFs MOC/diagrama/ambos, troca para DC-e ocultando a consulta específica, zero erros JS.
- Regressão estrita: ICMS isolado, 335 registros autorizados, múltiplas seleções, atributos, expansão, filtro, cinco áreas, remoção e ações coletivas, PDFs em três formatos. Testes de auditoria CSV/JSON e de VA06 com aviso complementar e três modalidades de PDF aprovados.
- Nenhum catálogo fiscal bruto alterado; diagnóstico de auditoria atualizado. Publicação remota, impressão física, todos os cenários históricos de navegador e validação XSD real não executados. Não alegar validação definitiva.

## Próximos passos
V2.3.42: cardinalidades e alternativas CG/CE, incluindo preservação de escolhas documentais e posterior confronto com XSD. Selecionar vários grupos CG/CE para estudo e impressão deve permanecer permitido. As versões V2.3.39/V2.3.40 ainda dependem da validação oficial; os cinco avisos estruturais não foram removidos. Obter o pacote 010h v.1.03 e executar o auditor antes de certificar relações, tipos, namespaces ou cardinalidades.

## Arquivos alterados ou novos
- `.github/workflows/validar.yml`
- `ARQUIVOS_SHA256.txt`
- `CHANGELOG.md`
- `README.md`
- `RELATORIO_TECNICO_V2_3_41.md`
- `VERSION`
- `public/EXPLORADOR_OFFLINE_COMPLETO.html`
- `public/app.js`
- `public/data/auditoria_xsd_nfe.json`
- `public/diagram-state.js`
- `public/index.html`
- `public/pdf-export.js`
- `scripts/nfe_xsd_audit.py`
- `tests/test_browser_physical_projection_v2341.py`
- `tests/test_physical_projection_v2341.js`

Pacote completo: 372 arquivos; incremental: 15 arquivos.
