# DF-e Data Explorer — V2.3.36-beta.1

## Escopo
Base: ZIP completo V2.3.35-beta.1. Ajuste visual solicitado antes da etapa de validação XSD. O número V2.3.36 é utilizado para esta atualização de interface, e não indica conclusão da validação fiscal anteriormente planejada.

## Alterações
- `public/app.js`: rótulos de nível compactos `N0`, `N1`, `N2`… sem limite fixo de profundidade. No MOC e no mapa impresso, usa-se a profundidade já calculada para a visualização; no diagrama, usa-se a quantidade de ancestrais do grafo atual. O explorador hierárquico utiliza sua profundidade de exibição. Não há renumeração de níveis ou mudança de relacionamentos. Grupos comuns exibem apenas o rótulo abreviado; avisos de sequência documental, vínculo pendente e contexto continuam explícitos. As colunas técnicas oficiais não foram modificadas. O formato também é utilizado nos diagramas horizontal, vertical e compacto de impressão.
- `public/index.html`, `public/pdf-export.js`: identificação da versão e cache dos recursos sincronizados.
- `public/EXPLORADOR_OFFLINE_COMPLETO.html`: reconstruído pelo script oficial a partir dos mesmos recursos.
- `VERSION`, `CHANGELOG.md`: identificação e histórico.
- `tests/test_browser_levels_v2336.py`: novo teste de navegador com seleção, níveis, avisos e três PDFs reais.
- `ARQUIVOS_SHA256.txt`: manifesto de integridade atualizado.
- Este relatório.

## Testes executados
- 80 testes Python da rotina de validação aprovados.
- Cinco suítes JavaScript aprovadas; sintaxe de app.js aprovada.
- `python scripts/prepare_release.py`: aprovado, com 1.201 registros brutos NF-e.
- `python tests/test_browser_levels_v2336.py`: Chromium, HTML offline em harness set_content, seleção de quatro registros, N0 e nível real do ICMSSN102, aviso de VA05, geração de MOC (1 página), diagrama (3 páginas) e ambos (4 páginas). Texto dos PDFs conferido; imagem do PDF MOC inspecionada. Nenhum erro JavaScript no cenário. O ICMSSN102 tem profundidade N5 no catálogo e projeção usados no teste, e não foi forçado a N6. O marcador documental N6 também aparece no PDF. A abreviação preserva o número calculado em cada visualização.
- `python tests/test_browser_xsd_review_v2335.py`: painel offline simulado, fila e exportação JSON aprovados.
- Auditoria local do grafo mantém 1.198 registros projetados e cinco avisos.
- Os 70 arquivos de `data/` e `public/data/` da base permanecem byte a byte idênticos. Nenhuma alteração em scripts do importador, XSD, lógica de seleção, grafo ou workflows. A versão do protocolo do auditor permanece 2.3.35 de propósito, para conservar compatibilidade com o diagnóstico publicado.

## Instalação e limites
Aplicar somente o ZIP incremental sobre a V2.3.35, mantendo os caminhos originais, inclusive `public/`. Não substituir os dados mais recentes do repositório pelo pacote completo: este representa o snapshot local V2.3.35. A publicação normal reconstrói o HTML com os catálogos do checkout. Após o deploy, recarregar com Ctrl+F5 e conferir V2.3.36 e o PDF.

Testes locais, sem publicação remota, impressão física, auditoria XSD real ou nova execução de toda a suíte histórica de navegador. As cinco pendências de hierarquia continuam abertas; o pacote oficial NF-e continua necessário. A próxima etapa estrutural deve usar a próxima numeração disponível e o pacote XSD oficial compatível.
