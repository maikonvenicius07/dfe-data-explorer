# DF-e Data Explorer — V2.3.46-beta.1

**Data:** 01/12/2026. **Base:** ZIP fornecido `dfe-data-explorer-main (4)(3).zip`, V2.3.45.2-beta.1.

## Escopo e decisão

A V2.3.45 reservou V2.3.46 ao motor gráfico do Diagrama XML, início da Fase 2. A última revisão também sugeriu hotfixes V2.3.45.3 (divergências XSD) e V2.3.45.4 (monitoramento/publicação). Como a V2.3.46 foi solicitada expressamente, esta entrega segue o escopo gráfico e mantém esses itens pendentes. Não representa certificação fiscal. Nenhum dado oficial, vínculo MOC, pacote XSD, snapshot ou relatório de auditoria XSD foi modificado intencionalmente.

## Implementação

- `layoutVisibleTree` em `public/diagram-state.js`: geometria independente da seleção, baseada em chaves internas e vínculos diretos presentes na projeção. Travessia iterativa, níveis relativos ao ramo visível, posicionamento dos pais no centro entre os filhos extremos, sem sobreposição de caixas. Conectores ortogonais em horizontal e vertical. Florestas parciais não inventam relações; ciclos excepcionais têm uma ligação de desenho omitida e sinalizada, sem mudar os dados.
- `public/app.js`: usa a nova geometria nos modos horizontal e vertical. Caixas de 66 px de altura (antes 86), espaços entre folhas de 12 px (antes 26 no horizontal), largura adaptada aos títulos da projeção, com limite e reticências; título completo e detalhes no tooltip. Controles de marcar, expandir e marcar ramo preservados. Referências não marcadas têm contorno tracejado e fundo neutro. Expansão por Enter/Espaço e tentativa de conservar posição do controle clicado, sujeita aos limites de rolagem. Modos compacto e Oracle mantidos.
- `public/styles.css`: foco e estados visuais dos controles. Fluxo Diagrama → MOC → Impressão mantido; nenhum comando de seleção implícita adicionado. Impressão usa seu motor anterior, já paginado; não é uma cópia geométrica exata do novo motor de tela. Continua restrita aos registros marcados, sem imprimir ancestrais de navegação não selecionados.
- `public/index.html`, `public/pdf-export.js` e HTML offline sincronizados com a versão 2.3.46. O contrato do diagnóstico XSD permanece 2.3.45.2, assim como o auditor e seu relatório. Não confundir versão da interface com versão do auditor.
- Novo teste de geometria integrado ao workflow de validação; novo teste de navegador executável com Playwright/Chromium.

## Testes executados

- Teste de geometria: horizontal/vertical, florestas parciais, ciclo, árvore sintética profunda com 10.000 nós e 14 catálogos reais; checagem de limites, ausência de sobreposição e correspondência das conexões ao pai interno. Aprovado.
- Comandos Python e Node do workflow `validar.yml`, após preparação local: todos os comandos executados retornaram 0. Auditoria consolidada documental aprovada nas verificações internas, sem certificação fiscal. A nova suíte gráfica também foi executada separadamente e integrada ao workflow.
- Chromium com HTML offline injetado por `set_content` (a navegação `file://` foi bloqueada pela política do ambiente): seleção individual de N02, expansão/recolhimento por teclado, projeção de selecionados, navegação MOC/impressão/retorno, modo vertical, troca para DC-e, viewport móvel e ausência de erros JavaScript. Aprovado.
- Regressão de impressão estrita `test_browser_strict_selection_v2337_hotfix.py`: PDFs reais de ICMS isolado em três formatos de diagrama e integrado, sem ROOT/A01/H01/M01 como registros; caso histórico de 335 registros, seleção múltipla, atributos, filtros, expansão e limpeza. Aprovado, sem erros JS.
- `prepare_release.py`: compilação dos artefatos online/offline, aprovada. Não houve publicação remota, execução dos workflows no GitHub ou teste em dispositivos físicos. Não foram executadas todas as suítes históricas de navegador. O teste de viewport móvel não substitui revisão visual em vários celulares.

## Próximos passos

Validar visualmente em produção com ICMS e IBS/CBS expandidos, conferir rolagem/zoom, considerar evolução da paginação gráfica e dos controles para grandes diagramas. Retomar as pendências XSD da V2.3.45.2 (W06d.1, caminhos ambíguos, vigências e diferenças de cardinalidade) mediante evidências e estabilização do monitoramento; não aplicar correções automáticas por coincidência de nome.

## Atualização

Aplicar incremental sobre a V2.3.45.2-beta.1 fornecida. Extraia na raiz do repositório e substitua somente os arquivos entregues, preservando `data/` e `public/data/` do repositório. Caso o monitor tenha atualizado a base após o ZIP recebido, execute `python scripts/prepare_release.py` antes do commit para reembutir o catálogo corrente; não retroceda snapshots. Use ZIP completo apenas se necessário, preservando atualizações de dados posteriores. Faça commit/push e confira o workflow Validar código e seleção, a publicação e a versão exibida. Ctrl+F5 após publicação.

**Contagem CI local:** 96 testes Python, 13 suítes JavaScript históricas (mais a nova suíte gráfica), auditorias CLI e checagens de sintaxe.

## Arquivos alterados ou criados
- `.github/workflows/validar.yml` — modificado
- `ARQUIVOS_SHA256.txt` — modificado
- `CHANGELOG.md` — modificado
- `README.md` — modificado
- `RELATORIO_TECNICO_V2_3_46.md` — novo
- `VERSION` — modificado
- `public/EXPLORADOR_OFFLINE_COMPLETO.html` — modificado
- `public/app.js` — modificado
- `public/diagram-state.js` — modificado
- `public/index.html` — modificado
- `public/pdf-export.js` — modificado
- `public/styles.css` — modificado
- `tests/test_browser_graph_v2346.py` — novo
- `tests/test_graph_layout_v2346.js` — novo
