# DF-e Data Explorer — V2.3.47-beta.1

**Data:** 02/12/2026. **Base:** `dfe-data-explorer-main (5)(1).zip`, V2.3.46-beta.1. A entrega continua a Fase 2 (navegação gráfica e impressão), conforme o planejamento anterior. Não é uma certificação fiscal.

## 1. Diagnóstico

O motor geométrico da V2.3.46 calcula a posição dos nós corretamente, mas o zoom ainda chamava `renderDiagram()`, substituindo todos os elementos SVG, reconstruindo controles e resultados de busca. Os comandos de navegação ficavam em opções avançadas; a tela cheia abrangia apenas a área rolável. A pesquisa restringia a apresentação aos primeiros 100 resultados. Na impressão horizontal, as ligações eram curvas, ao contrário da tela, e a quebra de nomes e a distribuição de colunas nem sempre favoreciam a leitura. A geometria de impressão tem de continuar independente das referências de navegação não marcadas.

## 2. Implementação

- Zoom altera exclusivamente dimensões do SVG, com âncora no centro da área ou no cursor em Ctrl+roda; preserva nós DOM, seleção e expansão. Atalhos +, −, 0 quando a área está focada. Limites de 5% a 250%; a escala baixa é uma visão geral, não uma escala de leitura. Diagramas excepcionalmente extensos podem exceder a tela mesmo no mínimo.
- Controles compactos junto ao diagrama: zoom, restaurar, centralizar nos dois eixos, ajustar à largura e ajustar à tela. Tela cheia abrange a área e os controles, com botão para sair. Arraste com captura do ponteiro, cancelamento e limpeza, sem capturar toques de seleção nem interferir intencionalmente na rolagem tátil nativa. Zoom volta a 100% na troca de documento.
- Busca apresenta correspondências exatas antes das parciais e pagina todos os resultados em blocos de 100; inclui chave interna exata para distinguir registros homônimos. Localizar continua revelando a hierarquia sem marcar automaticamente; selecionar permanece ação independente.
- Impressão: opção de usar o mesmo formato (horizontal, vertical ou compacto) da tela; DER Oracle não é XML oficial e retorna ao horizontal. O formato horizontal aprovado permanece padrão. Conectores ortogonais no SVG de impressão e PDF. Número de níveis por fragmento adaptado à largura medida das tags; título da tag em uma linha, com ajuste proporcional de fonte quando necessário, e metadados separados. Paginação por caminhos e referências de continuação continua sendo utilizada. A geometria não é uma captura da tela: a impressão se adapta ao papel, com possíveis repetições identificadas de nós selecionados entre páginas.
- Seleção estrita preservada: nenhuma referência de navegação não selecionada passa a ser registro de impressão. Os catálogos, XSD e históricos não sofreram alterações. O catálogo bruto NF-e/NFC-e recebido contém 1.201 registros; o relatório de comparação corrente do projeto distingue 1.168 registros ativos e 34 arquivados conforme sua lógica documental, com possível sobreposição de classificação. As pendências de auditoria XSD anteriores permanecem abertas.

## 3. Validação realizada

- Preparação online/offline (`python scripts/prepare_release.py`) concluída após os ajustes; 14 catálogos disponíveis.
- Os 36 comandos de validação locais do workflow (excluídas instalação de dependências e preparação, esta executada separadamente) retornaram 0: 96 testes Python, 14 suítes JavaScript, sintaxe e auditorias CLI. Essa execução começou antes dos últimos ajustes pontuais de busca e impressão; após os ajustes, repetiram-se checagem de sintaxe, geometria e as três suítes de navegador abaixo.
- `test_graph_layout_v2346.js`: horizontal, vertical, florestas, ciclo, 10.000 nós sintéticos e 14 catálogos reais, aprovado.
- `test_browser_navigation_v2347.py`: Chromium real com HTML offline; identidade do nó SVG mantida no zoom, seleção preservada, teclado, tela cheia, busca paginada, PDF real com ligações ortogonais e seleção estrita, relatório multipágina de ICMS em retrato e viewport móvel; aprovado sem erros JavaScript. Durante o desenvolvimento, o teste de multipágina precisou ser corrigido para consultar a seleção pela interface MOC (a variável interna não é global); a versão final passou.
- `test_browser_graph_v2346.py`: seleção e expansão pelo teclado, navegação MOC/impressão/retorno, modo vertical, DC-e e viewport móvel, aprovado.
- `test_browser_strict_selection_v2337_hotfix.py`: PDFs reais nos três formatos e integrado, caso de 335 registros escolhidos, ausência de ancestrais indevidos, atributos, filtros, expansão, limpeza e ação coletiva, aprovado.
- Comparação binária com o ZIP base: todos os 160 arquivos em `data/` e `public/data/` foram preservados. Nenhum arquivo original foi excluído.

## 4. Limitações e pendências

Não houve publicação no GitHub, teste em celular físico, execução remota do workflow ou teste de todos os navegadores. A suíte nova é executável localmente com Playwright, Chromium e PyMuPDF; não foi adicionada à CI, que não instala essas dependências. O modo de ajuste geral pode produzir texto pequeno. A paginação e geometria ainda não são idênticas à tela, por decisão de legibilidade e preservação da seleção estrita. A evolução do motor de paginação para vertical/compacto permanece pendente; não foram alteradas as regras fiscais ou o auditor XSD. Não foi refeita a auditoria fiscal externa.

## 5. Arquivos modificados ou novos

- `VERSION`, `README.md`, `CHANGELOG.md` — versão e documentação.
- `public/index.html`, `public/styles.css`, `public/app.js` — controles, busca, tela cheia, zoom, impressão horizontal e metadados de versão.
- `public/pdf-export.js` — identificação da versão do exportador e rodapé (o interpretador vetorial já reconhecia caminhos ortogonais).
- `public/EXPLORADOR_OFFLINE_COMPLETO.html` — regenerado.
- `tests/test_browser_navigation_v2347.py` — nova regressão de navegador.
- `RELATORIO_TECNICO_V2_3_47.md` e `ARQUIVOS_SHA256.txt` — relatório e manifesto.

## 6. Instalação

Extraia o ZIP incremental na raiz do repositório da V2.3.46-beta.1, substituindo os arquivos correspondentes. Se o monitor atualizou os dados após a geração do ZIP, mantenha esses dados e execute `python scripts/prepare_release.py` antes de publicar para sincronizar o catálogo embutido. Não sobrescreva catálogos ou snapshots mais recentes com o ZIP completo. Faça commit/push, confira o workflow e a versão publicada e utilize Ctrl+F5. Teste ICMS e IBS/CBS, zoom, busca, tela cheia e PDF. A entrega não faz push automaticamente.

## 7. Próxima evolução sugerida

Após validar a versão, aprofundar a paginação dos diagramas extensos, sobretudo vertical e compacto, com navegação entre fragmentos e controle de legibilidade; retomar separadamente as pendências documentais e XSD das versões anteriores mediante evidências oficiais, sem alterar automaticamente vínculos fiscais.
