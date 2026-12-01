# DF-e Data Explorer — V2.3.40-beta.1

Data: 01/12/2026. Base: V2.3.39 completa. Fase 1 — correção hierárquica **parcial**, não certificação definitiva.

## Evidências e decisão técnica
O MOC alvo NT 2026.008 v.1.01 (https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html), grupo VA, contém VA05–VA07 e referencia VA01, mas omite VA01–VA04. A NT 2021.004 v.1.31, seção 3.4, descreve VA01 obsItem sob H01 det; VA02 obsCont sob VA01; VA03 xCampo (atributo) e VA04 xTexto sob VA02; e VA05 obsFisco sob VA01, com VA06 e VA07. Fonte oficial: https://www.nfe.fazenda.gov.br/portal/exibirArquivo.aspx?AspxAutoDetectCookieSupport=1&conteudo=cg5YiSwNBcU%3D#page=11 . Texto consultado na busca oficial; a captura visual do PDF falhou por redirecionamento circular. A fonte anterior não comprova vigência no release atual. Por isso o complemento é provisório, identificado, sem XPath confirmado.

A listagem nacional encontrada mantém a referência 010h v.1.03 (13/11/2026), NT 2026.008 v.1.01. Nenhum pacote compatível foi encontrado na base; a auditoria continua retornando código 3 (aguardando pacote). Não foi utilizado esquema substituto nem efetuada correção automática por nome.

## Implementação
- Complemento de VA01–VA04 exclusivamente na projeção da NT alvo, se os quatro IDs estiverem ausentes e a assinatura dos registros H01/VA05–VA07 for exata e única. Se fonte futura contiver algum registro ou mudar a referência, não sintetizar o grupo. Chaves estáveis VA01–VA04; nenhuma alteração do catálogo bruto, nenhuma chave existente alterada.
- Sete registros VA01–VA07 ligados pelo mesmo grafo de seleção/diagrama; aviso `Complemento NT · XSD pendente`, inclusive MOC, PDF e dicionário. Fonte anterior identificada; todos os sete têm XPath nulo até confirmação. Atributos não confundidos com elementos.
- Caminho documental separado do XPath indicativo: construído pelo pai interno explícito e somente quando chega à raiz NFe sem ciclos. Marcadores de sequência não são tags; atributos têm @. Não transforma candidatos em caminhos físicos certificados. Ficha técnica mostra caminho e fonte complementar; copiar XPath desabilitado quando não confirmado.
- Auditoria JSON/CSV inclui caminho documental e fonte complementar. Revisão permanece sem autocorreção. Controles de seleção, expansão e impressão estrita mantidos.
- Teste unitário do complemento, da proteção contra versões e fontes diferentes e da paridade dos grafos, incluído no workflow. HTML offline e versões de assets/PDF sincronizados.

## Indicadores
| Indicador | Antes | Depois |
|---|---:|---:|
| Registros brutos | 1201 | 1201 |
| Projeção consultável | 1188 | 1192 |
| Históricos | 10 | 10 |
| Registros complementares | 0 | 4 |
| Ramos sem pai resolvido | 2 | 1 |
| Registros nesses ramos | 6 | 3 |
| Avisos prioritários | 5 | 5 |
| Elegíveis para XSD | 1123 | 1127 |
| Comparados com XSD real | 0 | 0 |

## Pendências prioritárias
- UB109 gCredPresIBSZFM: referência UB14a não estrutural; sem pai resolvido; não fundir com UB131.
- N26b vICMSSubstituto: relacionamento documental provisório com ICMSST.
- UB90 gIBSMonoAdValorem: autorreferência MOC; vínculo provisório, não confirmar variante.
- VA01 obsItem: recuperado com evidência de NT anterior, confirmar ramo e vigência no XSD atual (substitui aviso de VA05 órfão).
- ZZ01 Signature: pai documental A01; posição física e namespace exigem XSD correspondente.

## Testes executados
- 86 testes Python do workflow, aprovados; sete suítes JS, aprovadas; verificação de sintaxe de app.js e diagram-state.js.
- Auditoria hierárquica: paridade dos grafos, chaves únicas, ausência de ciclos, 1 ramo órfão. Testes antigos de recuperação mantidos na projeção histórica de referência; teste de saneamento atualizado para contar 3 registros no ramo remanescente.
- Chromium: atributo VA06 selecionado sozinho, MOC/prévia/diagrama sem linhas adicionais, avisos presentes nos PDFs MOC/diagrama/ambos, sem erros JS.
- Regressão estrita: ICMS sozinho, seleção múltipla, atributos, expansão/recolhimento, filtros, cinco visualizações, remoção, 335 registros do ICMS sem pais desmarcados e geração de PDFs; aprovado.
- Auditoria offline: CSV/JSON e cobertura, três modalidades PDF e zero erros JS; aprovado após reconstrução final.
- Não realizados: validação com ZIP oficial, publicação remota, impressão física, toda suíte histórica de navegador. Os testes de esquema usam fixtures controladas. Não considerar a etapa V2.3.40 definitivamente encerrada.

## Continuidade
Obter pacote 010h v.1.03 no Portal Nacional (https://www.nfe.fazenda.gov.br/portal/listaConteudo.aspx?tipoConteudo=BMPFMBoln3w%3D), enviar ZIP original ou colocar em data/xsd_manual/nfe/010h_v1.03.zip e rodar `python scripts/nfe_xsd_audit.py` / ação Auditar XSD NF-e. Conferir evidências antes de liberar qualquer XPath provisório. Próxima versão prevista: V2.3.41 — separação MOC × XML, condicionando certificação final à obtenção do pacote.

## Arquivos alterados
- `.github/workflows/validar.yml`
- `ARQUIVOS_SHA256.txt`
- `CHANGELOG.md`
- `README.md`
- `RELATORIO_TECNICO_V2_3_40.md`
- `VERSION`
- `public/EXPLORADOR_OFFLINE_COMPLETO.html`
- `public/app.js`
- `public/data/auditoria_xsd_nfe.json`
- `public/diagram-state.js`
- `public/index.html`
- `public/pdf-export.js`
- `scripts/nfe_xsd_audit.py`
- `tests/test_browser_hierarchy_complement_v2340.py`
- `tests/test_browser_sanitation_v2338.py`
- `tests/test_browser_xsd_coverage_v2339.py`
- `tests/test_hierarchy_complement_v2340.js`
- `tests/test_sanitation_v2338.js`

Pacote completo: 369 arquivos; incremental: 18 arquivos. Todos os arquivos originais estão presentes.
