# DF-e Data Explorer — V2.3.37-beta.1

Data: 01/12/2026. Base: pacote completo V2.3.36-beta.1 (355 arquivos). Escopo: navegação entre as três etapas, com preservação da seleção e expansão. Esta versão não conclui a auditoria XSD fiscal.

## 1. Causa raiz

Em `public/index.html`, o `nav#workflowSteps` continha três elementos `span` com `data-flow-step`. A função `activateView()` somente atualizava a indicação visual `aria-current="step"`; não existia listener de clique para `data-flow-step`. Os indicadores não eram controles interativos, inclusive por teclado. Os botões antigos e as rotas internas de `go()` funcionavam; não foi necessário mudar URLs, reconstruir as páginas ou introduzir um roteador. A reprodução é consistente com a captura do usuário.

## 2. Implementação

- Substituição dos três `span` por `button type="button"`, preservando os textos, a numeração, a ordem e o indicador da etapa atual. Estilos compactos, estados de hover e foco visível, sem criar uma nova barra.
- `goWorkflowStep()` centraliza os cliques e usa a função `go()` existente. Protege documentos indisponíveis e evita nova renderização ao clicar na própria etapa.
- Entrada no MOC: ativa a árvore XML integrada e a projeção dos selecionados (ou estrutura completa quando não há seleção). Limpa filtros locais de grupo/pesquisa no MOC para que não ocultem a seleção. Não chama `reveal()` e não recria o grafo; respeita grupos abertos e fechados. A projeção é compartilhada com o diagrama, como antes. O botão Visualizar leiaute selecionado utiliza a mesma função.
- Entrada na impressão: usa a seleção integrada, inclusive com zero registros. Nesse caso, exibe orientação e mantém as ações de PDF e impressão desabilitadas. O conteúdo, formato, orientação e modo de visibilidade escolhidos não são redefinidos pela barra de etapas. Se todos os marcados estiverem ocultos pelo recolhimento, apresenta mensagem específica. O modo Todos os selecionados inclui campos recolhidos; o modo Somente selecionados visíveis os omite, sem desmarcá-los.
- Retorno ao diagrama: reutiliza documento, seleção e grafo da sessão. A navegação não executa `normalize()` nem troca o documento.
- Revisão dos demais controles: os pontos dos campos sem filhos no Explorador Hierárquico eram botões de expansão sem ação útil. Tornaram-se indicadores `span`, sem foco de botão. As setas de grupos permanecem funcionais e possuem `aria-expanded` e nome acessível. A inspeção de botões HTML habilitados e visíveis, incluindo os painéis avançados das três etapas e as demais cinco telas, localizou os controles vinculados por `onclick` ou `addEventListener`. Os quatro comandos auxiliares do diagrama que usam `addEventListener` foram exercitados, assim como a expansão da árvore. Não é uma certificação funcional de todos os controles, inclusive os dependentes de servidor ou dados ausentes.
- Versão HTML, cache de assets, exportador e nome do PDF sincronizados em 2.3.37. HTML offline reconstruído pelo script oficial. Protocolo do auditor XSD permanece 2.3.35 para compatibilidade. Nenhuma alteração nos motores de seleção e hierarquia, catálogos, monitoramento, importador ou workflows.

## 3. Testes executados

- 80 testes Python de validação aprovados (`pytest` nos 13 módulos previstos no workflow); cinco suítes JS aprovadas; sintaxe de `app.js` aprovada. `prepare_release.py` aprovado com 1.201 registros brutos NF-e. Auditoria do grafo executada: 1.198 registros projetados e cinco avisos continuam presentes.
- Novo `tests/test_browser_workflow_v2337.py`, Chromium + Playwright + PyMuPDF, com os catálogos reais existentes. Aprovados os seis trajetos: Diagrama→MOC, Diagrama→Impressão, MOC→Diagrama, MOC→Impressão, Impressão→Diagrama, Impressão→MOC. Em todos os trajetos com seleção, mantidos cinco campos (I05/NCM, I08/CFOP, N02/ICMS00, N04/ICMS20, Q01/PIS), sem reabrir o ramo I01 recolhido nem fechar os demais ramos observados. Pais contextuais não foram marcados. Reexpansão manual recuperou os campos marcados. A etapa ativa acompanhou todos os cliques.
- Acesso à impressão sem registros: aprovado. Visibilidade de selecionados e retorno preservando a opção escolhida: aprovados. Prévia presente e downloads reais: MOC 1 página, Diagrama 1 página, ambos 2 páginas. Textos extraídos com PyMuPDF incluem versão 2.3.37 e os cinco campos. Os números de páginas se referem somente ao cenário de teste.
- Navegação por teclado (Enter) e viewport de 390 px: aprovados. Alternância NF-e/DC-e com seleção isolada e recuperação da sessão NF-e: aprovada. Comandos auxiliares: marcar/desmarcar ramo, localizar MOC, ficha técnica e expansão da árvore: aprovados. Nenhum erro JavaScript nesses cenários.
- Teste separado usando o HTML principal e os módulos JS/CSS reais, carregados explicitamente no Chromium sem rede: navegação e manutenção de uma seleção aprovadas, sem erros JavaScript. Tentativa anterior de navegação HTTP interceptada foi bloqueada pelo ambiente (`ERR_BLOCKED_BY_ADMINISTRATOR`); portanto não equivale a uma publicação real. O teste final não depende de conexão externa.
- Reprodução local: `python tests/test_browser_workflow_v2337.py` (requer Playwright, PyMuPDF e Chromium no PATH ou navegador Playwright instalado). Não adicionada instalação de navegador ao workflow remoto; a rotina de validação existente foi mantida.

## 4. Arquivos alterados e criados

| Arquivo | Alteração |
|---|---|
| public/index.html | Botões e versão dos assets |
| public/styles.css | Estados interativos e indicador de folha |
| public/app.js | Navegação compartilhada, estado vazio, folha não expansível e versão |
| public/pdf-export.js | Versão do PDF |
| public/EXPLORADOR_OFFLINE_COMPLETO.html | Reconstrução sincronizada |
| VERSION | 2.3.37-beta.1 |
| CHANGELOG.md | Histórico da atualização |
| tests/test_browser_workflow_v2337.py | Novo teste de regressão |
| RELATORIO_TECNICO_V2_3_37.md | Este relatório |
| ARQUIVOS_SHA256.txt | Integridade do pacote completo |

## 5. Preservação, instalação e limites

Todos os 70 arquivos das pastas `data/` e `public/data/` permanecem idênticos byte a byte à V2.3.36. Nenhum arquivo anterior excluído. O ZIP incremental contém apenas os dez arquivos novos ou modificados, com conteúdo idêntico aos correspondentes do ZIP completo. O manifesto SHA256 descreve o snapshot completo local, não o estado futuro dos catálogos dinâmicos do GitHub.

Aplicar o incremental sobre a V2.3.36 na raiz do repositório, mantendo os caminhos; o pipeline de publicação reconstrói o HTML offline com os dados do checkout. Não substituir dados mais recentes do repositório pelo ZIP completo. Após publicar, usar Ctrl+F5, conferir V2.3.37 e repetir os seis trajetos. Não foi feita publicação remota, impressão física, nova rodada completa da suíte histórica de navegador ou validação em todos os 14 documentos fiscais; os testes de navegador desta versão cobriram NF-e/NFC-e e DC-e. O pacote XSD oficial ainda é necessário para resolver as cinco pendências anteriores.
