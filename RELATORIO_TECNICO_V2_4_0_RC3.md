# DF-e Data Explorer — V2.4.0 RC3

**Data:** 03/12/2026 | **Base:** V2.4.0-rc.2 | **Status:** implementação e testes locais; homologação remota pendente.

## 1. Escopo, diagnóstico e decisão de versão

As imagens fornecidas mostram que o mapa opcional “Estrutura hierárquica dos registros selecionados” utiliza uma lista hierárquica com recuos, mesmo quando o formato horizontal é escolhido. O código da RC2 confirma que `mocStructuralMap` era chamado independentemente de `printDiagramFormat`; os outros modelos de diagrama para papel tinham algoritmos próprios. O novo modelo deve preservar os antigos.

A captura mostrava V2.3.53, mas a consulta ao arquivo VERSION do repositório GitHub, em 03/12/2026, retornou `2.4.0-rc.2`. A base completa RC2 foi recuperada da biblioteca. Por isso, a entrega é a próxima candidata RC3, e não uma atualização sobre V2.3.45.3. O GitHub não foi modificado. A atualização incremental deve ser aplicada à RC2 e a preparação dos artefatos deve ser executada novamente se o monitoramento tiver alterado os dados desde o snapshot recuperado.

## 2. Implementação

- Nova opção `faithful` — **Árvore XML — Fiel ao diagrama da tela** no seletor Diagrama para papel. Disponível para o diagrama isolado, ambos e o mapa opcional da tabela MOC. Os modelos existentes permanecem disponíveis e o valor padrão não foi alterado.
- O novo `faithfulPrint` utiliza `diagramTreeLayout`, que chama `DfeDiagramState.layoutVisibleTree` (mesmo motor horizontal da tela), e `diagramShape` com modo de papel. Preserva geometria horizontal, cores dos grupos/elementos/atributos, título, detalhe e metadados (nível, ID, ocorrência, tipo, CG/CE quando aplicável). Remove botões, estados de interação e caixas de seleção. Monocromático também é suportado.
- Layout local de cada fragmento: largura medida dos nomes, conectores ortogonais, escala física preservada e agrupamento de irmãos/descendentes que cabem no papel. A geometria é adaptada à página, portanto não há promessa de identidade pixel a pixel com o diagrama interativo completo. Descrições longas podem ser abreviadas nas caixas, como na tela; a tabela MOC continua disponível para os detalhes.
- A seleção vem exclusivamente de `buildPrintSelectionData` e `orderedScope`. Nenhum pai desmarcado é adicionado. Cada registro aparece uma única vez no novo modelo por seção. Uma conexão direta entre nós selecionados aparece como linha quando estão no mesmo fragmento e como referência de continuidade identificada por `F` quando estão em fragmentos diferentes. O número F identifica o fragmento, não a página física de um relatório combinado. A referência de entrada contém fragmento e identificação do pai; o conjunto de arestas pode ser conferido nos atributos técnicos do SVG. Não são inventadas conexões por meio de ancestrais omitidos.
- Reaproveitamento do conversor vetorial do PDF, sem capturas raster. Prévia e PDF utilizam o mesmo conteúdo SVG e a mesma estrutura de planejamento físico. A fonte gráfica de 9 pt usa o piso de escala de 10 pt nominal do modelo para evitar redução adicional; a escala cresce para 11/12 pt. A fonte das informações auxiliares é menor que a do título.
- A4 e A3, retrato e paisagem, permanecem disponíveis. Os arquivos online e offline foram reconstruídos, com cache e verificação do exportador atualizados para RC3.

## 3. Como usar

1. Selecionar os registros no Diagrama XML.
2. Abrir a Central de Impressão. Em Conteúdo, escolher Leiaute do MOC para obter tabela e mapa, ou Diagrama XML para obter somente o diagrama.
3. Abrir Configurações avançadas de impressão → Diagrama para papel → Árvore XML — Fiel ao diagrama da tela.
4. Se o conteúdo for MOC, marcar Incluir mapa hierárquico (opcional). Em Ambos, o mapa adicional continua opcional.
5. Escolher A4/A3, orientação, margens e fonte; conferir a prévia e baixar PDF direto.

## 4. Testes executados

Chromium local, com PDF aberto por PyMuPDF e inspeção visual do exemplo renderizado. Verificações automatizadas: paridade de seleção por chave e unicidade, todas as arestas diretas selecionadas cobertas por conexão local ou referência entre fragmentos, ausência de controles interativos e contexto desmarcado, títulos completos, cor das caixas comparada à tela na seleção pequena, caixas dentro da área SVG e sem interseção, contagem de páginas da prévia igual à do PDF, páginas não vazias, ausência de imagens raster e texto dentro dos limites físicos. A comparação de geometria é estrutural e visual por amostra, não pixel a pixel de todas as páginas.

| Cenário | Papel | Registros | Fragmentos | Páginas PDF | Continuações entre fragmentos |
|---|---|---:|---:|---:|---:|
| Seleção de ICMS/PIS, diagrama isolado | A4 paisagem | 5 | 1 | 1 | 0 |
| Seleção pequena, mapa opcional + MOC | A4 retrato | 5 | 2 | 3 | 2 |
| Ramo ICMS completo | A3 paisagem | 333 | 31 | 31 | 163 |
| Ramo IBS/CBS, monocromático, 12 pt | A3 retrato | 172 | 13 | 13 | 105 |
| Catálogo consultável NF-e/NFC-e inteiro | A4 paisagem | 1.168 | 157 | 157 | 650 |
| DC-e, seleção parcial | A4 paisagem | 24 | 4 | 4 | 17 |
| CT-e, seleção parcial | A3 paisagem | 24 | 3 | 3 | 14 |

A contagem de 333 corresponde exclusivamente ao ramo N01, e o teste histórico de 335 acrescenta det/imposto. O teste de regressão de seleção confirmou os 335 registros e nenhum pai desmarcado. Não foram detectados erros JavaScript nos cenários do novo teste.

- 126 testes Python do workflow aprovados; 15 suítes JavaScript aprovadas; 38 comandos locais do job de testes aprovados (sem reinstalar dependências). O gate de liberação foi reexecutado com RC3 e passou.
- Seis suites de navegador anteriores aprovadas: desempenho e caches (14 catálogos), saúde do monitoramento, navegação e zoom, seleção estrita em cinco áreas, impressão horizontal anterior em quatro combinações de papel e proteção contra exportador de outra RC.
- Nova suíte de navegador adicionada a `.github/workflows/validar.yml`, incluindo sete cenários reais de PDF. A execução remota do workflow não foi realizada.

### Evidência visual real

![Amostra de uma página do PDF vetorial, renderizada para conferência](docs/v240rc3/exemplo_pdf_vetorial.png)

## 5. Formato personalizado: avaliação e limites

O formato de uma única página gigante é viável em tese, mas não foi implementado nesta RC. Uma árvore integral pode exceder os limites de dimensão e compatibilidade dos leitores de PDF; seria necessário avaliar o dimensionamento, `/UserUnit`, versão do PDF, memória, impressão física e compatibilidade do plano de prévia. Evitou-se alterar a infraestrutura de papel já aprovada. A seleção total permanece multipágina, sem reduzir tudo a uma fonte ilegível. O exemplo de 157 páginas não é garantia de redução de páginas diante de todos os modelos anteriores; o número depende da seleção, do papel, das margens e da fonte. Há referências em vez de linhas físicas nas transições entre páginas. Não foi realizada impressão física, validação remota, ou nova certificação fiscal XSD.

## 6. Arquivos alterados e preservação

- `public/app.js`: novo modelo, desenho compartilhado, paginação e integração do mapa.
- `public/index.html`: seletor novo e versão/cache; `public/pdf-export.js`: identificação RC3, motor vetorial original preservado.
- `public/EXPLORADOR_OFFLINE_COMPLETO.html`: reconstruído a partir dos ativos atuais.
- `public/data/saude_monitoramento.json`: manifesto derivado atualizado para RC3, sem alteração de catálogo ou esquema.
- `VERSION`, `README.md`, `CHANGELOG.md`, `ARQUIVOS_SHA256.txt`: documentação e integridade.
- `tests/test_browser_faithful_print_v240rc3.py`, `.github/workflows/validar.yml`: testes de regressão.
- `docs/v240rc3/exemplo_pdf_vetorial.png` e este relatório: evidência e documentação.

Nenhum arquivo bruto de catálogo, histórico fiscal, XSD, motor de seleção ou motor hierárquico foi modificado. As pendências fiscais anteriores permanecem.

## 7. Instalação segura

Aplicar somente o ZIP incremental sobre V2.4.0 RC2, mantendo a estrutura de diretórios e sem sobrescrever catálogos com cópias antigas. Se houver atualizações automáticas posteriores ao snapshot, executar `python scripts/prepare_release.py` para reconstruir HTML online/offline e manifesto a partir dos dados atuais. Conferir `python scripts/release_gate.py`, executar o workflow Validar código e seleção, e fazer Ctrl+F5 após a publicação. O ZIP completo é uma cópia do snapshot de referência, não deve substituir dados mais recentes do repositório.
