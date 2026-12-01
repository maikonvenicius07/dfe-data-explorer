# DF-e Data Explorer — V2.3.38-beta.1

Data: 01/12/2026. Base: ZIP completo V2.3.37.1 aprovado pelo usuário. Primeira versão do roteiro oficial de 49 atualizações. Escopo: saneamento documental NF-e/NFC-e, sem certificar XSD.

## Diagnóstico e evidências
- Fonte MOC: https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html — NT 2026.008 v.1.01 no snapshot local. Na consulta atual, B31 está riscado e a observação informa transferência ao grupo BB. A seção de monofasia distingue layout antigo e reformulado. A fonte documenta a exclusão de indPag, nLote, qLote, dFab, dVal e clEnq do leiaute 4.00.
- A V2.3.37.1 já separava seleção de contexto, mas ainda projetava registros históricos e classificava ramos sem pai como N0.
- O catálogo bruto de 1.201 registros não foi regravado. A projeção anterior de 1.198 registros (após deduplicações conhecidas) agora tem 1.188 registros consultáveis e 10 arquivados. A expressão consultável não equivale a vigente nem validado pelo XSD. Os registros históricos continuam no catálogo de origem e disponíveis em painel somente consulta/exportação JSON.

## Registros históricos separados
| ID | Campo | Motivo |
|---|---|---|
| B05 | indPag | Excluído no leiaute 4.00 |
| B31 | gCompraGov | Transferência documentada para BB01 |
| B32 | tpEnteGov | Descendente de B31 |
| B33 | pRedutor | Descendente de B31 |
| B34 | tpOperGov | Descendente de B31 |
| K02 | nLote | Excluído no leiaute 4.00 |
| K03 | qLote | Excluído no leiaute 4.00 |
| K04 | dFab | Excluído no leiaute 4.00 |
| K05 | dVal | Excluído no leiaute 4.00 |
| O02 | clEnq | Excluído no leiaute 4.00 |

BB01 permanece na projeção, com seus próprios descendentes. As chaves dos registros consultáveis foram preservadas. Seleções salvas que incluíam registros arquivados não terão esses registros incluídos na seleção normal; não há transferência automática de marcação para o grupo BB.

## Variantes e vínculos
- UB84 gIBSCBSMono anterior: 24 registros; reformulado: 64 registros. Identificação por conteúdo do ramo, não só pelo ID repetido. Ambas as variantes continuam consultáveis para análise, com indicação de vigência pendente; a escolha de estrutura aplicável permanece para V2.3.39 e V2.3.44.
- UB109 e VA05: dois ramos sem pai resolvido, seis registros incluindo descendentes. O rótulo Pendente substitui a profundidade aparente N0 e também indica descendentes de ramos sem pai confirmado. Nenhum pai fictício criado. Continuam disponíveis para seleção documental expressa; o relatório indica a pendência.
- N26b, UB90 e ZZ01: avisos provisórios preservados. Total de cinco avisos originais permanece. Nenhum XPath pendente foi certificado.
- A comparação XSD não declara uma variante vigente apenas porque seu caminho coincide com o esquema.

## Implementação
- public/diagram-state.js: projeção documental separada de registros brutos; propagação de histórico, classificação de variantes e ramos sem pai.
- scripts/catalog_core.py: preserva exclusão quando ID e tag são integralmente riscados via s/strike/del ou estilo inline line-through; não usa trechos riscados isolados. Inclui metadados de exclusão na comparação.
- scripts/monitor_documents.py: inclui metadados na comparação automática.
- scripts/audit_nfe_hierarchy.js e scripts/nfe_xsd_audit.py: compartilham projeção saneada; checagem de pai presente, ramos pendentes e variantes; diagnóstico regenerado sem XSD.
- public/app.js: aplica projeção nas telas, identifica pendências e variantes; mantém seleção única. Histórico somente consulta na Central de Atualizações. Exportação JSON do histórico. Versão e cache atualizados em public/index.html e public/pdf-export.js; HTML offline reconstruído pelo script oficial.
- .github/workflows/validar.yml: novos testes de saneamento; documentação e VERSION atualizados.

## Testes efetivamente executados
- 82 testes pytest (suítes do workflow de validação mais 2 novos), aprovados.
- 6 suítes JavaScript: diagram_progressive, selection_logic, integrated_selection, hierarchy_recovery, nfe_hierarchy e sanitation, aprovadas; auditoria estrutural executada.
- Chromium offline: regressão estrita da V2.3.37.1, ICMS isolado, seleção de 335 registros sem ROOT/A01 como linhas extras, filtros, atributos, múltiplos ramos, expansão, cinco áreas e remoção; PDF em formatos horizontal/vertical/compacto e integrado. Aprovado.
- Chromium offline: pesquisa gCompraGov mostra BB01, não B31; UB109 não é N0; duas variantes e ramo pendente selecionados isoladamente, três linhas no MOC e PDF com avisos nas opções MOC, diagrama e ambos; consulta e download do histórico com 10 registros; zero erros JS nesses cenários. Aprovado.
- Teste do importador usa HTML controlado para marcações riscadas; não foi executada nova importação do HTML bruto do portal.
- Catálogos de outros DF-e não alterados; suíte de recuperação hierárquica passou. Não foi realizada nova rodada completa de testes históricos do navegador para todos os DF-e.

## Limitações e próximos passos
- Pacote oficial 010h v.1.03 ainda ausente; auditoria permanece aguardando-pacote. Não certificamos relações XML, cardinalidades ou vigência. O MOC ainda tem dois ramos sem pai confirmado e três vínculos provisórios.
- A marcação de exclusão por classes CSS externas ou por textos diferentes da regra explícita pode precisar de nova análise. A projeção usa evidências específicas; não remove registros por mera repetição de ID. Outros registros omitidos na importação (por exemplo numerações alfanuméricas como 162b1) devem ser investigados na conferência integral; não há recuperação por suposição nesta versão.
- A publicação GitHub Pages e a impressão física não foram executadas. Base utilizada foi o ZIP V2.3.37.1 entregue, não uma nova cópia remota do repositório. Se houver atualização automática posterior do catálogo, use o incremental e preserve os dados recentes; o painel de auditoria pode solicitar nova execução por diferença de snapshot.
- A V2.3.39 será a validação com XSD oficial; V2.3.40 correções comprovadas. O roteiro aprovado permanece.

## Arquivos da atualização incremental
- `.github/workflows/validar.yml`
- `ARQUIVOS_SHA256.txt`
- `CHANGELOG.md`
- `README.md`
- `RELATORIO_TECNICO_V2_3_38.md`
- `VERSION`
- `public/EXPLORADOR_OFFLINE_COMPLETO.html`
- `public/app.js`
- `public/data/auditoria_xsd_nfe.json`
- `public/diagram-state.js`
- `public/index.html`
- `public/pdf-export.js`
- `scripts/audit_nfe_hierarchy.js`
- `scripts/catalog_core.py`
- `scripts/monitor_documents.py`
- `scripts/nfe_xsd_audit.py`
- `tests/test_browser_sanitation_v2338.py`
- `tests/test_browser_strict_selection_v2337_hotfix.py`
- `tests/test_sanitation_v2338.js`
- `tests/test_sanitation_v2338.py`
