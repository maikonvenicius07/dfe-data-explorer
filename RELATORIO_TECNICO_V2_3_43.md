# DF-e Data Explorer — V2.3.43-beta.1

## 1. Escopo e fontes
Fase 1 — auditoria dos grupos tributários, base V2.3.42 completa. A auditoria cobre o catálogo NF-e/NFC-e da base local (NT 2026.008 v.1.01, snapshot 30/11/2026 18:15:48 UTC). Foram consultados em 01/12/2026 o [Leiaute MOC](https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html) e as [Regras de Validação](https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/RegrasDeValida%C3%A7%C3%A3o.html), especialmente as seções de totalização W, W01, W02 e W03. A referência técnica do snapshot não comprova identidade integral com a página online; nem a comparação documental nem o rótulo de NT substituem a validação oficial. Não foi encontrado ZIP XSD oficial compatível na base, e o auditor continua em `aguardando-pacote` (0 registros comparados ao XSD oficial).

## 2. Implementação
- `taxAudit` em `public/diagram-state.js`: projeção de leitura independente, por chave estável e âncoras com ID, tag e pai documental. Atribui cada registro a uma família pelo ancestral mais próximo. Mantém o ramo UB109 sem pai na família crédito-pendente, sem propor vínculo fictício. I11c e VB01 são incluídos como valores do item. Inclui itens, totalizadores, retenções, devolução, II e os impostos previstos no roteiro. Não modifica o grafo, seleção ou registros originais.
- Marcadores transversais FCP, ST-candidato, monofásico, IBS-UF, IBS-Mun, CBS e crédito presumido são inferidos dos nomes no contexto hierárquico. São pistas de pesquisa, não regras de incidência, nem lista exaustiva de modalidades; podem sobrepor-se. O diagnóstico separa vínculo pendente, variante e documentação com XSD pendente. Preserva a identificação das duas variantes UB84. Registra IDs repetidos sem deduplicação. Compara quatro listas de grupos CG diretos com os elementos esperados no snapshot de referência; isso não certifica famílias de choice XSD.
- 42 referências documentais item × totalizador: revisão manual de regras selecionadas (W01a, W03/W04, W11–W14, W19–W22, W33, W35–W56 etc.), mais referências explícitas nas observações do leiaute e a ausência observada W06d.1. Os candidatos são localizados por ID no contexto tributário correto. Regras e observações preservam a fonte, as chaves e condições resumidas; não são fórmulas executáveis, não substituem todas as exceções ou vigências. Os registros não referenciados não são classificados como erros. Para W04, W13/W14 e W21/W22, por exemplo, as condições de CST e ICMS/ISSQN ficam diferenciadas. W33-10 permanece identificado como implementação futura conforme regra consultada. Se a referência NT da base mudar, o painel sinaliza a necessidade de revisar referências fixadas. Mesmo que coincida, é preciso conferir a versão e a fonte antes de usar fiscalmente.
- Nova consulta recolhível em Diagrama XML > Opções avançadas > Auditoria dos grupos tributários e totalizadores (MOC), com pesquisa, filtro por família e situação/marcador, indicadores, avisos, tabela de referências e exportação JSON integral. A tabela visual limita a 100 registros; o JSON exporta todos. A consulta é específica de NF-e/NFC-e e não marca registros nem altera o PDF. O motor do auditor XSD mantém a funcionalidade e tem seu identificador de versão atualizado. HTML offline regenerado.

## 3. Resultado documental
| Família | Registros |
|---|---:|
| ICMS | 333 |
| ICMSUFDest | 10 |
| IPI | 16 |
| II | 5 |
| PIS | 22 |
| PISST | 9 |
| COFINS | 22 |
| COFINSST | 9 |
| ISSQN | 17 |
| IS | 11 |
| IBS/CBS | 196 |
| Tributos devolvidos | 4 |
| Crédito presumido com pai pendente | 3 |
| Raiz imposto e valor aproximado | 2 |
| Valores do item | 2 |
| Total geral | 3 |
| ICMSTot | 29 |
| ISSQNtot | 13 |
| Retenções | 8 |
| ISTot | 2 |
| IBSCBSTot | 33 |
| **Total no escopo** | **749** |

São 749 dos 1.192 registros consultáveis, incluindo 56 marcadores documentais; 657 classificados como documental-XSD pendente, 21 com vínculo pendente próprio ou herdado, 71 de variante pendente sem vínculo sinalizado (88 com variante no total; categorias de situação são prioritárias). 93 IDs repetidos no escopo, não 93 erros. São 67 registros CG/CE no escopo. As listas de CG diretos do snapshot apresentam 22 em ICMS (inclui NB01), 2 em IPI, 4 em PIS, 4 em COFINS, sem discrepâncias em relação à lista documental de referência usada. Não é uma comprovação de exclusividade no XSD.

## 4. Pendência nova: W06d.1
O MOC online apresenta na ordem 331.04a, ID W06d.1, `qBCMonoRet`, pai W02, categoria E, ocorrência 0-1, tamanho 13v2, referência ao somatório do campo N43a. O campo N43a está presente, mas o ID W06d.1 não consta dos 1.201 registros brutos nem dos 1.192 projetados. Das 42 referências selecionadas, 41 tiveram ambos os lados localizados no escopo documental, uma ficou pendente. Não se conclui ainda se a causa é a versão/snapshot, a extração ou o esquema. Não inserimos o registro automaticamente: revisar importador, data e pacote correspondente antes de corrigir. A existência desse alerta não significa 41 fórmulas fiscais validadas. Ficam pendentes também N26b, UB90, UB109, VA01 e ZZ01 das versões anteriores, e a vigência das variantes.

## 5. Testes realizados
- 87 testes Python do workflow: aprovados (3,04 s na execução local). Dez suítes JavaScript, verificação de sintaxe e auditoria do grafo: aprovadas. Nova suíte testa as 749 chaves, modalidades, condições de totalização, falta de W06d.1, variantes, IDs repetidos, filtro de contexto, catálogo sem mutação, alteração da referência e seleção livre. Teste adversarial remove Q02 e confirma alerta de modalidade.
- Chromium com HTML offline: pesquisa/filtros por família e FCP, referências distintas W13/W21, exportação 749 registros/42 referências, seleção simultânea de CNPJ/CPF/ICMS00/ICMS20, MOC e prévia com as quatro chaves, download dos PDFs MOC/diagrama/ambos e mudança para DC-e (painel oculto), sem erros JS.
- Regressão Chromium de seleção estrita: ICMS isolado, cenário das imagens com 335 registros selecionados e PDF real; seleção múltipla, atributos, filtros, expansão, cinco áreas, remoção, seleção de ramo e limpeza; ação coletiva filtrada; sem erros JS. Os registros pais desmarcados não são adicionados como registros.
- Comparação byte a byte dos pacotes com a base; catálogos fiscais brutos preservados, incremental somente arquivos novos/modificados; nenhuma exclusão.

## 6. Limitações e continuidade
Não foi realizada auditoria de cada regra de validação fiscal, cálculo de tributos, validação de instâncias XML, certificação de namespaces/choices/ocorrências XSD ou vigência. As regras selecionadas e os vínculos documentais exigem confirmação no pacote oficial. Não houve publicação no GitHub, impressão física nem execução de toda a suíte histórica de navegador. A decisão foi implementar auditoria de leitura sem modificar a estrutura fiscal ou o visual principal. As versões 2.3.39 e 2.3.40 continuam parcialmente concluídas. Próxima versão planejada: V2.3.44 — controle de versões e vigências, com prioridade para rastrear alterações entre snapshots e preservar evidências, incluindo a pendência W06d.1.

## 7. Arquivos alterados/criados

- `.github/workflows/validar.yml`
- `ARQUIVOS_SHA256.txt`
- `CHANGELOG.md`
- `README.md`
- `RELATORIO_TECNICO_V2_3_43.md`
- `VERSION`
- `public/EXPLORADOR_OFFLINE_COMPLETO.html`
- `public/app.js`
- `public/data/auditoria_xsd_nfe.json`
- `public/diagram-state.js`
- `public/index.html`
- `public/pdf-export.js`
- `scripts/nfe_xsd_audit.py`
- `tests/test_browser_tax_audit_v2343.py`
- `tests/test_tax_audit_v2343.js`

Completo: 379 arquivos; incremental: 15 arquivos.
