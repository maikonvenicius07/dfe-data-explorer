# DF-e DATA EXPLORER — V2.3.44.1-beta.1

## 1. Objetivo e escopo
Correção pontual solicitada na formatação do Leiaute do MOC, com base no ZIP V2.3.44 completo. V2.3.45 fica reservada à auditoria final do roteiro. Não houve mudanças em relações fiscais, níveis documentais, seleção, expansão, filtros, monitoramento, dados oficiais ou configuração de impressão. Data: 01/12/2026.

## 2. Diagnóstico
Na referência visual fornecida, vCBSMonoRet é quebrado letra a letra por excesso de recuo. No código anterior, o recuo da tabela em tela era de 18 px por nível (12 px em tela pequena), com coluna Campo limitada. Na prévia e na impressão, o recuo dependia de uma estimativa fixa de espaço (mínimo 3 pt, máximo 19 pt) e a coluna tinha pesos definidos por formato; o algoritmo vetorial `wrap` fragmentava palavras longas em caracteres. Regras genéricas de `overflow-wrap:anywhere` na tabela impressa favoreciam a quebra. O grafo não é a causa: um mesmo caminho profundo deve permanecer íntegro e visualmente compacto.

## 3. Implementação
- `public/app.js`: mede o nome em Arial, reserva espaço para o nome completo, controles e recuos. A coluna em tela tem mínimo de 260 px e cresce conforme o conteúdo. Passo horizontal comum por tabela entre 3 e 7 px, adaptado à profundidade máxima. Não altera o valor de `data-depth`, os IDs, chaves, relações ou a seleção. Reutiliza a projeção de trilhos baseada nos caminhos e apresenta linhas compactas na tabela interativa. A tabela preserva rolagem horizontal em telas estreitas.
- `public/styles.css`: nomes em linha única, sem `word-break` ou `overflow-wrap` destrutivo; controles preservados e avisos/descrições podem quebrar normalmente. Recuo e trilhos compartilham a mesma unidade visual. Colunas curtas compactas, Campo medido, Descrição e Observação proporcionais. Reduz preenchimento vertical da tabela em tela. Os trilhos da impressão têm espessura de 0,85 pt. As células da coluna Campo alinham texto e conectores no topo.
- `configureMocPrintTable`: pesos base ajustados (ordem, ID, Campo, Descrição, Ele, Pai, Tipo, Ocor., Tam., Observação: 7/8/28/24/4/7/5/6/6/28); reserva de largura física pela maior necessidade entre os nomes medidos + respectivo recuo + 35 pt de folga, considerando papel, margens, fonte e colunas escolhidas. Passo global de 2,5 a 6 pt, recalculado pela profundidade. Preserva alinhamento dos trilhos em todas as páginas. Colunas restantes compartilham espaço proporcionalmente. Caso extremo: se um nome ultrapassar o espaço mesmo após redistribuição, apenas o nome pode receber fonte menor, em vez de divisão por letras; recomendar papel maior nesses casos. Não houve necessidade de alterar nomes do catálogo.
- `public/pdf-export.js`: PDF direto consome a mesma largura e passo que o HTML. Nomes são renderizados como uma única linha de texto pesquisável, com medição e eventual ajuste de fonte localizado. Mantém wrapping normal para descrições, observações e caminhos de referência. Linhas vetoriais mais finas. Identificação da versão atualizada, inclusive nome do arquivo PDF e verificação de compatibilidade entre HTML e exportador. O botão Imprimir/PDF continua usando exatamente os mesmos bytes que o download.
- Artefato offline regenerado com `python scripts/prepare_release.py`. Módulos de seleção, grafo e auditoria XSD permanecem idênticos à base. Versão do mecanismo de auditoria XSD 2.3.44 mantida, pois ele não foi modificado.

## 4. Testes e evidências
| Teste | Resultado |
|---|---|
| 91 testes Python da workflow | Aprovados |
| 11 suítes JS da workflow e suíte JS adicional de alternância de ramos | Aprovadas (12 arquivos JS executados) |
| Auditoria estrutural existente | Executada, sem mudança de grafo; XSD pendente |
| Tabela, 1440, 768 e 390 px | 27/27 nomes em uma única linha e dentro da célula em cada resolução |
| Catálogo NF-e/NFC-e completo | 1192/1192 nomes horizontais, sem ultrapassar a célula na tabela renderizada |
| PDF A4 retrato, 10 pt, margem 12 mm | 27/27 nomes íntegros; 4 páginas |
| PDF A4 retrato, 12 pt, margem 18 mm | 27/27 nomes íntegros; 7 páginas |
| PDF A4 paisagem, 10 pt, margem 12 mm | 27/27 nomes íntegros; 4 páginas |
| PDF A3 retrato, 10 pt, margem 12 mm | 27/27 nomes íntegros; 2 páginas |
| PDF A3 paisagem, 10 pt, margem 12 mm | 27/27 nomes íntegros; 2 páginas |
| Botão Imprimir e baixar PDF | Bytes idênticos no teste A4 retrato |
| Seleção estrita | ICMS isolado, 335 registros no cenário anterior, cinco áreas, filtros, atributos, expansão, desmarcação e seleção coletiva |
| Preservação dos dados | 70 arquivos de dados fiscais/monitoramento idênticos byte a byte |

Os testes de geometria usam Chromium/Playwright e `Range.getClientRects()`: verificam que cada nome ocupa uma única linha e permanece nos limites da célula. O teste dos 27 registros inclui raízes e ramos profundos de ICMS, IBS, CBS, variantes monofásicas, vCBSMonoRet, pAliqEfetRegIBSMun e ICMSPrevistoPagtoAntecip. O teste completo da tabela cobre os 1192 registros consultáveis, não implica que todos tenham sido impressos. A saída PDF foi conferida pelo PyMuPDF: nomes completos numa linha, conteúdo pesquisável e coordenadas horizontais dentro da página; foram inspecionadas imagens da tabela e páginas de PDF. Os 27 registros incluem alguns ancestrais explicitamente selecionados; não houve acréscimo de pais não selecionados. A regressão de 335 registros confirma a regra de seleção estrita. A quantidade de páginas varia conforme tamanho do papel, fonte, margens e texto das observações; não se sacrifica o conteúdo para impor uma página.

## 5. Limitações
Teste de navegador realizado localmente no Chromium, não em todos os navegadores, aparelhos físicos ou todos os DF-e. Não houve impressão física, publicação GitHub ou execução de toda a suíte histórica de navegador. O PDF foi testado em cinco combinações de configuração com a amostra indicada e na regressão do ICMS; não em todas as combinações possíveis. A solução preserva textos completos e pode exigir rolagem horizontal na tela ou mais páginas quando as descrições/observações são extensas. Não é uma validação fiscal: a obtenção e a conferência com o XSD oficial permanecem pendentes. Não se modificou o catálogo para resolver o problema visual.

## 6. Entrega e instalação
Aplicar o ZIP incremental sobre a V2.3.44, mantendo a estrutura de pastas. Se a base for diferente, preferir ZIP completo. Após publicação, usar Ctrl+F5 e testar o campo vCBSMonoRet no MOC e PDF. O manifesto SHA-256 contém os hashes dos arquivos, exceto de si próprio. A próxima etapa continua sendo V2.3.45 — auditoria final NF-e/NFC-e.

## 7. Arquivos novos ou modificados
- `ARQUIVOS_SHA256.txt`
- `CHANGELOG.md`
- `README.md`
- `RELATORIO_TECNICO_V2_3_44_1.md`
- `VERSION`
- `public/EXPLORADOR_OFFLINE_COMPLETO.html`
- `public/app.js`
- `public/index.html`
- `public/pdf-export.js`
- `public/styles.css`
- `tests/test_browser_moc_spacing_v2344_hotfix.py`

Projeto completo: 386 arquivos. Incremental: 11 arquivos.
