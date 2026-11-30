# DF-e Data Explorer — V2.3.31-beta.1
## Simplificação da interface e fluxo em três etapas

Data: 30/11/2026. Base: ZIP completo V2.3.30 Hotfix Publicação 01, recuperado nesta conversa (328 arquivos). A imagem da barra mencionada não veio anexada nesta mensagem; a auditoria da interface foi feita diretamente no HTML, CSS e JS da base, com inspeção visual no Chromium. Não houve nova importação fiscal, alteração de regras fiscais ou publicação no GitHub.

## 1. Diagnóstico

O MOC exibia pesquisa, filtros, modo de visualização, expansão, seleção em massa e impressão simultaneamente. O diagrama tinha múltiplas barras, comandos de impressão redundantes e pesquisa ocupando espaço continuamente. A impressão apresentava as opções de página e ajustes técnicos ao mesmo tempo. O Explorador e o Dicionário também concentravam comandos em barras extensas. Vários controles são utilizados pelos manipuladores JS existentes: remover indiscriminadamente os elementos com IDs provocaria falhas de inicialização e regressões.

## 2. Implementação

- A aplicação e a troca de documento passam a abrir o Diagrama XML (decisão para seguir a ordem solicitada); a árvore inicia recolhida quando o documento não tem estado anterior. A seleção inicial continua vazia. Ao retornar a um documento durante a sessão, a seleção e expansão armazenadas são preservadas.
- Indicador de etapa: 1 Diagrama XML, 2 Leiaute do MOC, 3 Impressão. Não é uma nova fonte de estado; acompanha a tela ativa e fica oculto nos módulos técnicos e catálogos pendentes.
- Diagrama: ações principais de tela cheia e visualizar leiaute, contador de selecionados, somente selecionados e limpar seleção. A pesquisa é um painel recolhível; não ocupa uma coluna do desenho enquanto fechado. Seleção individual, expansão e marcação de ramo continuam nos nós. Filtros, formatos alternativos, exportações SVG/PNG, expansão global e detalhes do nó ficam em Opções avançadas. Atalhos antigos de impressão do diagrama foram ocultados, mantendo seus IDs/manipuladores por compatibilidade: as opções correspondentes estão na Central de Impressão. Zoom e ajustes do desenho são disponibilizados no menu avançado.
- MOC: a barra extensa deixa de ser exibida por padrão. O título, contador, Editar seleção e Imprimir/PDF formam a área principal. A apresentação XML integrada passa a ser a opção inicial, mantendo as dez colunas e ancestrais de contexto. Filtros, modos editoriais/técnicos, seleção em massa, legenda e acesso ao Explorador, Dicionário e XSD continuam em Opções avançadas e consultas técnicas. O botão de passagem do diagrama abre a projeção selecionada se houver seleção; sem seleção permite consultar a estrutura completa sem marcar campos. Recolher não desmarca.
- Central de impressão: mantém em destaque conteúdo (MOC/Diagrama/Ambos), alcance (todos os selecionados/visíveis), papel e orientação. Fonte, margens, paginação, colunas, cores e outras opções ficam em Configurações avançadas. Prévia, download PDF, abertura para impressão, CSV e seleções salvas permanecem disponíveis. Voltar ao leiaute não apaga seleção.
- Explorador e Dicionário: barras de pesquisa, filtros e comandos foram recolhidas em menus de uso eventual. Exportações específicas do Dicionário permanecem acessíveis.
- Em telas pequenas, cabeçalho mais compacto, comandos com quebra de linha e área de diagrama com rolagem interna. Limpar seleção no diagrama ou MOC desativa a projeção exclusiva para evitar tela vazia. Troca de documento fecha os menus de diagrama/MOC e reposiciona a rolagem do diagrama.
- Nenhuma mudança no motor de seleção (`selection.js`), relações (`diagram-state.js`), algoritmos de PDF (somente versão em `pdf-export.js`), catálogos, dados, histórico, XSD, importadores, rotinas de monitoramento e workflows do hotfix anterior. IDs e armazenamento por documento foram preservados.

## 3. Arquivos alterados e novos

| Arquivo | Finalidade |
|---|---|
| VERSION | 2.3.31-beta.1 |
| public/index.html | Organização visual e controles recolhíveis; fluxo de etapas |
| public/styles.css | Layout, menus discretos, espaço de desenho e responsividade |
| public/app.js | Tela inicial, estado visual, navegação, contador, nome PDF e limpeza da projeção |
| public/pdf-export.js | Identificação da versão |
| public/EXPLORADOR_OFFLINE_COMPLETO.html | Regenerado a partir da mesma versão e catálogos |
| tests/test_publication_v232.py | Expectativa de tela inicial atualizada para o Diagrama; demais verificações mantidas |
| tests/test_browser_simple_v2331.py | Novo teste de navegação, menus recolhidos, seleção, PDFs e catálogos |
| CHANGELOG.md | Histórico da versão |
| RELATORIO_TECNICO_V2_3_31.md | Este relatório |
| ARQUIVOS_SHA256.txt | Manifesto de integridade do pacote completo, excluindo o próprio manifesto |

## 4. Testes executados

- `python scripts/prepare_release.py`: versão, seed NF-e (1.173 registros), registro de documentos e HTML offline reconstruídos.
- 67 testes Python das suítes previstas no workflow de validação: todos passaram (inclui hotfix Pages, importação, monitoramento MOC/XSD, proteção de dados, publicação e compatibilidade do HTML offline).
- 4 suítes JavaScript passaram: expansão progressiva, seleção, integração, recuperação de vínculos. `node --check` em app.js, selection.js, diagram-state.js, documents.js e pdf-export.js passou.
- `python tests/test_browser_simple_v2331.py`: Chromium local, HTML offline real. Confirmou a abertura direta no diagrama, menus avançados fechados e reabertura de controles, pesquisa sem seleção automática, seleção de cinco registros NF-e (I05, I08, N02, N04, Q01), reprodução no MOC, ausência de campo não escolhido, recolhimento bilateral sem desmarcar, impressão de todos versus visíveis e isolamento de estado de todos os 14 catálogos (NF-e/NFC-e e 13 adicionais). Os três PDFs foram baixados e lidos com PyMuPDF: MOC 1 página; diagrama 1 página; ambos 2 páginas. Todos apresentaram V2.3.31 e os IDs I05/N02. Zero erros JavaScript nesse teste.
- Verificação de layout em 1440×900 e 390×844, com capturas de tela; documento móvel sem rolagem horizontal externa na abertura (390 px). Diagrama permanece com rolagem própria. Verificação visual do estado inicial.
- Comparação byte a byte com o ZIP-base: nenhum arquivo original removido; todos os arquivos em `data/` e `public/data/` preservados. Workflows do hotfix preservados.

## 5. Limitações e decisões

O menu de seleção avançada continua disponível quando solicitado, para não excluir recursos técnicos já aprovados. A seleção/expansão integrada utiliza os vínculos atuais do catálogo, sem inventar pais para registros ainda não verificados; os avisos de cobertura e XSD permanecem. Não foi realizada a suíte histórica integral de testes de navegador, a validação física de impressão, a execução remota de Actions nem a conferência de todos os PDFs de todos os catálogos. Não se certifica a publicação ou coleta XSD real a partir destes testes locais.

## 6. Instalação

A atualização incremental é relativa à V2.3.30 com o Hotfix Publicação 01 aplicado. Se ainda estiver na V2.3.30 original, aplique primeiro o hotfix anterior. Extraia o incremental e envie os arquivos preservando a estrutura de pastas. Não substitua os catálogos/históricos online pelo ZIP completo, que contém o estado local anterior. Configure Settings > Pages > Source > GitHub Actions, conforme a correção anterior. Confira o workflow de validação e de publicação; após publicação, recarregue com Ctrl+F5. Abra o Diagrama, selecione campos, acesse o MOC e a Central de Impressão. O HTML offline pode ser usado diretamente para teste.
