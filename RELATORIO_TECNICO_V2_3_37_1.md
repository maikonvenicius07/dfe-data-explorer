# DF-e Data Explorer — V2.3.37.1-beta.1

Data: 01/12/2026. Base: V2.3.37-beta.1, ZIP completo entregue anteriormente. Hotfix pontual de seleção, sem consumir a versão V2.3.38 do roteiro aprovado.

## 1. Causa raiz

A classe `HierarchicalSelection` já mantinha a marcação individual em um conjunto de chaves (`selected`), separado do grafo e da expansão. O problema ocorria na projeção de resultados. `xmlEntries(only)` recuperava `contextKeys()` (seleção mais ancestrais) para permitir navegar pelos ramos; `renderMoc()` não filtrava novamente as linhas pelas chaves marcadas. `buildPrintSelectionData()` também construía `all` com a união dos selecionados e ancestrais, e `integratedMoc()`, `graphPrint()` e `horizontalPrint()` consumiam essa lista. O mapa estrutural opcional acrescentava ancestrais independentemente. Assim, o contador de selecionados estava correto, mas a tabela e o PDF continham registros de contexto extras. A captura do usuário é consistente com esse comportamento.

## 2. Correções

- `renderMoc()`: na projeção somente selecionados, cada linha deve pertencer à seleção explícita e atender ao filtro. A travessia continua respeitando os grupos expandidos/recolhidos. O modo completo permanece disponível para consulta e edição.
- `buildPrintSelectionData()`: os registros de saída (`rows` e `all`) são exclusivamente as chaves marcadas, intersectadas com a visibilidade quando essa opção for escolhida. Nenhum fechamento transitivo de ancestrais entra no conteúdo do relatório.
- `orderedScope()`: percorre o grafo completo na ordem hierárquica antes de projetar as chaves marcadas, preservando a profundidade original mesmo quando os pais estiverem omitidos.
- `integratedMoc()` e `mocStructuralMap()`: tabela e mapa opcional recebem apenas os registros autorizados. A coluna Pai e referências textuais de caminho/continuação podem mencionar nomes/IDs de ancestrais, sem criar registros, descrições, tipos, cardinalidades ou atributos adicionais.
- Diagrama impresso: o mesmo escopo restrito alimenta as três representações (horizontal, vertical e compacta). Conectores entre caixas somente quando o pai direto também está selecionado; não são inventadas ligações diretas entre ancestrais não adjacentes. Referências repetidas de registros marcados em páginas distintas continuam permitidas para continuidade.
- Diagrama interativo: no modo somente selecionados, ancestrais necessários à navegação são referências não marcadas, sem descrições, cardinalidades ou tipos adicionais. Permanecem os comandos para expandir/recolher e a possibilidade de selecionar explicitamente o próprio nó ou ramo. O modo completo permanece inalterado. Essa decisão mantém a navegação funcional mesmo quando o pai não foi selecionado.
- Os dois auxiliares de impressão legados (`printableDiagram` e `integratedScope`) também deixam de permitir expansão indevida do escopo. A seleção individual, coletiva, filtrada e por ramo mantém a lógica anterior.
- A Central de Impressão, a prévia e o PDF direto compartilham o escopo restrito. Sem seleção, ou sem selecionados visíveis quando escolhido esse modo, a geração do PDF permanece desabilitada.
- Identificação dos assets, HTML, PDF e cache atualizada para 2.3.37.1. O HTML offline é gerado pelo script oficial.

## 3. Testes executados

- 80 testes Python de validação aprovados (os 13 módulos previstos no workflow existente).
- Cinco suítes JS aprovadas: test_diagram_progressive_v234.js, test_selection_logic_v23.js, test_integrated_selection_v235.js, test_hierarchy_recovery_v2329.js e test_nfe_hierarchy_v2333.js. Incluem marcação coletiva, IDs distintos, independência de expansão e seleção.
- Sintaxe do JavaScript e preparação da publicação aprovadas. Auditoria NF-e executada sem alterar a base; as pendências de XSD permanecem.
- Novo teste `tests/test_browser_strict_selection_v2337_hotfix.py` em Chromium/Playwright, com o catálogo real carregado no HTML offline pelo harness `set_content` (o ambiente bloqueia navegação direta por file://). PyMuPDF verifica os PDFs baixados.

| Cenário | Resultado observado |
|---|---|
| Inicialização sem seleção e impressão vazia | Aprovado; nenhum registro e PDF desabilitado |
| ICMS marcado individualmente, sem NFe, infNFe, det e imposto | Aprovado; exatamente N01 na tabela, prévia, mapa e diagrama |
| PDF de MOC, diagramas horizontal/vertical/compacto e relatório integrado | Aprovado; downloads reais com texto ICMS, sem descrições dos ancestrais desmarcados |
| Marcação de campos de grupos diferentes (ICMS, NCM e total) | Aprovado; igualdade de conjuntos de chaves |
| Filtro NCM no MOC | Aprovado; seleção continua com três chaves |
| Recolher/expandir ramo de produtos | Aprovado; seleção preservada; modo visíveis restringe a saída, modo todos mantém o campo recolhido |
| Desmarcar NCM pelo MOC e total pela prévia | Aprovado; remoção imediata da seleção e do conteúdo |
| Selecionar atributo versao sem selecionar infNFe | Aprovado |
| Sincronização Diagrama/MOC/Dicionário/Explorador/Impressão | Aprovado no cenário exercitado |
| Seleção coletiva do ICMS sem marcar ancestrais | Aprovado |
| Reprodução das imagens: det + imposto + ramo ICMS | Aprovado; 335 chaves autorizadas, sem ROOT/A01 como linhas no MOC/prévia; PDF baixado com modalidades esperadas e sem as descrições dos dois pais |
| Limpar seleção e selecionar filtrados | Aprovado; conjunto corresponde à ação explícita |
| Erros JS nos cenários novos | Nenhum |

O teste de regressão anterior `tests/test_browser_workflow_v2337.py`, ajustado à regra nova, também passou: seis trajetos de navegação, três modalidades de PDF, alternância NF-e/DC-e, teclado, viewport móvel, comandos auxiliares e HTML/CSS/JS separados carregados no Chromium sem HTTP. Nenhum erro JS nos cenários executados.

A contagem de 335 refere-se à seleção reproduzida na base local, não à quantidade de linhas visíveis quando alguns ramos estão recolhidos. A conferência do PDF utilizou extração textual e a igualdade exata dos conjuntos de chaves na fonte e prévia; não constitui verificação visual de todas as páginas de todos os relatórios possíveis.

## 4. Arquivos novos ou modificados

- `public/app.js`: projeção estrita, referências de navegação e escopos de impressão.
- `public/index.html`: identificação da versão e invalidação de cache.
- `public/pdf-export.js`: identificação da versão do PDF.
- `public/EXPLORADOR_OFFLINE_COMPLETO.html`: reconstruído com os mesmos módulos.
- `VERSION`, `CHANGELOG.md`: controle da versão.
- `tests/test_browser_strict_selection_v2337_hotfix.py`: teste novo.
- `tests/test_browser_workflow_v2337.py`: expectativas de navegação ajustadas para ausência de linhas ancestrais não marcadas; expansão via referência do diagrama.
- `RELATORIO_TECNICO_V2_3_37_1.md`: este relatório.
- `ARQUIVOS_SHA256.txt`: manifesto de integridade do pacote local.

## 5. Preservação e limites

Todos os 70 arquivos de `data/` e `public/data/` foram preservados byte a byte em relação à V2.3.37. Não há arquivos excluídos. Motores `selection.js` e `diagram-state.js`, importadores, monitoramento, CSS e workflows permanecem intactos. O teste de navegador novo abrange NF-e/NFC-e e a regressão de navegação inclui DC-e, não todos os catálogos; a suíte histórica inteira não foi executada. Testes antigos que exigem linhas de contexto em relatórios representam comportamento substituído pela regra nova. Não foi feita publicação no GitHub, impressão física ou validação fiscal dos XSD oficiais. A seleção de ramos CG/CE continua livre para fins de documentação.

Aplicar o ZIP incremental na raiz do repositório sobre a V2.3.37, preservando os caminhos. Preferir o incremental para não substituir dados dinâmicos mais recentes. Após publicação, usar Ctrl+F5 e conferir a versão 2.3.37.1. O próximo desenvolvimento programado permanece V2.3.38 — saneamento estrutural do catálogo.

Para reproduzir o teste novo: `python tests/test_browser_strict_selection_v2337_hotfix.py` (Playwright, Chromium e PyMuPDF). O teste não foi incorporado ao workflow remoto nesta correção pontual.
