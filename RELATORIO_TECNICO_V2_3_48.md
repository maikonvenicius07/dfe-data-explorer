# DF-e Data Explorer — V2.3.48-beta.1

**Data:** 02/12/2026. **Base:** ZIP completo V2.3.47-beta.1 entregue anteriormente. Escopo: paginação e legibilidade dos diagramas e navegação da prévia. Nenhuma alteração de conteúdo fiscal.

## 1. Diagnóstico

Na versão anterior, o formato vertical adotava uma altura uniforme baseada na maior caixa do fragmento; o compacto criava páginas separadas por família, mesmo com espaço disponível. A prévia apresentava todas as páginas em uma lista rolável, sem navegação direta. Cada fragmento gráfico ocupava uma página física, independentemente de sua altura. A impressão horizontal já utilizava relações ortogonais e seleção estrita e foi preservada, com reserva adicional para o cabeçalho da primeira página.

## 2. Implementação

- Vertical e compacto: o novo motor calcula a altura de cada caixa a partir do conteúdo, mantém a tag em uma linha, separa metadados da descrição, e desenha somente relações diretas entre registros efetivamente selecionados. No vertical, cada nível recebe altura suficiente para a maior caixa daquele nível. No compacto, os recuos são adaptados à largura útil e os conectores seguem a hierarquia local do fragmento.
- Cada registro selecionado é apresentado uma vez como principal nos formatos vertical e compacto. Quando uma relação atravessa a divisão de fragmentos, somente um pai selecionado pode reaparecer como referência tracejada, identificada pela parte de origem. Não se acrescentam pais não marcados, nem se altera a seleção. Contagem por fragmento exclui referências repetidas.
- Aproveitamento do papel: fragmentos verticais/compactos curtos podem compartilhar uma página física quando cabem simultaneamente nas métricas HTML e do exportador vetorial. Caso não caibam, inicia-se outra página. Há reserva para o cabeçalho inicial; escala reduzida é sinalizada quando a fonte estimada da tag fica abaixo de 8 pt. O formato horizontal mantém sua própria estratégia de divisão por caminhos, com reserva inicial adicional; não recebe o novo agrupamento de fragmentos.
- Prévia: botões Anterior/Próxima e seletor de página sincronizado com a rolagem, apresentados somente quando há múltiplas páginas planejadas. Não entram no PDF nem alteram a seleção. A prévia mantém a revisão das linhas do MOC existente.
- Versões dos assets, exportador PDF e pacote offline sincronizadas; README atualizado para indicar 1.201 registros brutos no catálogo NF-e/NFC-e presente na base. Não se trata de certificação fiscal ou de nova consulta ao portal oficial.

## 3. Validação executada

1. `python scripts/prepare_release.py`: concluído, 14 catálogos disponíveis e versão 2.3.48. `node --check` aprovado para app e exportador. Os 36 comandos locais de validação do workflow retornaram 0 (96 testes Python e 14 suítes JavaScript, além das checagens e auditorias CLI). A execução foi anterior ao último ajuste de agrupamento; após esse ajuste repetiram-se a preparação, sintaxe e os testes de navegador abaixo.
2. `test_browser_print_v2348.py` (Chromium e PyMuPDF): 28 registros selecionados de dois ramos ICMS e campos NCM/CFOP; conjunto exato de registros, uma ocorrência primária por registro, referências restritas aos selecionados, caixas sem sobreposição e dentro do SVG, tags estimadas >= 8 pt, navegação Anterior/Próxima, PDF com texto pesquisável e dentro dos limites da página. A4 retrato, tamanho real. Vertical: 8 fragmentos em 3 páginas físicas; compacto: 3 fragmentos em 3 páginas físicas. A prévia e o PDF direto tiveram a mesma contagem de páginas nestes casos. Renderizadas e inspecionadas visualmente as primeiras páginas dos dois formatos. A medição intermediária do vertical sem agrupamento produziu 8 páginas; redução de 5 páginas nesse caso específico, não uma comparação geral de desempenho com a V2.3.47.
3. `test_browser_navigation_v2347.py`: zoom preservando DOM, teclado, tela cheia, busca paginada, impressão horizontal, seleção estrita e viewport móvel, aprovado. A expectativa de versão agora lê VERSION dinamicamente.
4. `test_browser_graph_v2346.py`: navegação, seleção, teclado, formato vertical na tela, DC-e e viewport móvel, aprovado.
5. `test_browser_strict_selection_v2337_hotfix.py`: PDFs reais em três formatos e integrado, regressão de 335 registros marcados, ausência de ancestrais indevidos, filtros, expansão, seleção coletiva, atributos, remoção na prévia e limpeza, aprovado. As quatro suítes de navegador não detectaram erros JavaScript. Durante a implementação, os primeiros testes de download encontraram uma constante de versão antiga; corrigida e retestada antes da entrega.
6. Comparação binária do ZIP anterior: todos os 160 arquivos `data/` e `public/data/` preservados; nenhum arquivo original removido. O catálogo NF-e/NFC-e contém 1.201 registros brutos, conforme base recebida. Nenhuma regra fiscal, cardinalidade, arquivo XSD ou vínculo documental foi alterado.

## 4. Limitações

A geometria do PDF continua adaptada ao papel e não equivale a captura da tela; o formato horizontal ainda pode repetir registros selecionados em fragmentos de caminho. Tags excepcionalmente longas ou fragmentos muito extensos podem exigir redução de escala; o aviso estima o tamanho da tag no SVG, não certifica a legibilidade de todo texto do PDF. Em casos não testados, a prévia HTML e o PDF podem divergir em número de páginas por métricas de fontes; o aviso anterior permanece. Ctrl+P do navegador conserva o fluxo contínuo anterior, enquanto Baixar PDF direto e Abrir PDF para imprimir utilizam o plano físico. A nova regressão abrange A4 retrato e os casos descritos; não foram testadas exaustivamente todas as combinações de papel, fonte e orientação, todos os catálogos em PDF, nem dispositivos físicos. Não houve publicação no GitHub, teste remoto, alteração de workflow ou nova auditoria fiscal externa. Pendências XSD anteriores permanecem abertas. Testes Chromium adicionais são locais e requerem Playwright, Chromium e PyMuPDF.

## 5. Arquivos alterados ou criados

- `VERSION`, `README.md`, `CHANGELOG.md` — atualização da versão e documentação.
- `public/app.js` — motor de paginação, agrupamento, referências e navegação de prévia.
- `public/index.html`, `public/styles.css` — controles compactos de página e assets versionados.
- `public/pdf-export.js` — versão e rodapé do PDF (motor vetorial preservado).
- `public/EXPLORADOR_OFFLINE_COMPLETO.html` — regenerado.
- `tests/test_browser_navigation_v2347.py` — expectativa de versão dinâmica.
- `tests/test_browser_print_v2348.py` — nova regressão.
- `RELATORIO_TECNICO_V2_3_48.md`, `ARQUIVOS_SHA256.txt` — documentação e manifesto.

## 6. Instalação

Extraia o incremental na raiz do repositório da V2.3.47-beta.1, substituindo os arquivos correspondentes. O ZIP não inclui modificações de catálogos. Se os monitores atualizaram os dados após a entrega, preserve os dados mais recentes e execute `python scripts/prepare_release.py` para regenerar o HTML embutido antes de publicar. Faça commit/push e confirme o workflow; após publicação use Ctrl+F5. Teste os três formatos, MOC e relatório integrado antes de considerar a versão aprovada.

## 7. Próxima evolução sugerida

Após validação pelo usuário, avaliar paginação horizontal de ramos muito profundos e controles de legibilidade para diferentes tamanhos de papel, ampliando testes de impressão; manter as pendências de auditoria XSD em etapa separada, dependente de evidências oficiais.
