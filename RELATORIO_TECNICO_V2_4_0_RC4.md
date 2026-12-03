# DF-e Data Explorer — V2.4.0 RC4
## Árvore XML compacta por ramos e redução da fragmentação do PDF

**Base:** V2.4.0 RC3 completa, entregue anteriormente. **Escopo:** impressão gráfica, mantendo os demais modelos e os dados fiscais. Sem alterações no motor de seleção ou nos vínculos originais do catálogo.

## 1. Diagnóstico do PDF real enviado pelo usuário

Arquivo `DFE_NFE_MOC_V2_4_0-rc_3_A4_landscape.pdf`: 92 páginas, A4 paisagem, margem de 12 mm, fonte nominal de 10 pt (conferida pelas métricas do PDF). O documento efetivamente utilizou o formato `horizontal` (modelo anterior), não o novo `faithful` da RC3. O diagrama de 334 registros está dividido nas páginas 1–41, o mapa opcional redundante nas páginas 42–67 e o leiaute do MOC nas páginas 68–92. Cada fragmento gráfico antigo contém 6–10 registros primários (média 8,15); a repetição de caixas de referência e das descrições completas consome espaço. Exemplos: ICMS00 começa na página 1 e termina na página 2; na página 15, a continuação de um ramo FCP aparece separada de seu grupo anterior. A extração e inspeção visual das páginas confirmaram que há grande área vazia, sobretudo à esquerda ou à direita de ramos pouco profundos. O objetivo é reduzir a fragmentação sem comprimir a fonte a ponto de ficar ilegível.

## 2. Implementação

- Nova opção **Árvore XML — Compacta por ramos (recomendado)**, identificador `faithful-compact`, selecionada por padrão em uma nova sessão. Os formatos anteriores, inclusive `faithful` detalhado da RC3 e `horizontal`, continuam disponíveis e inalterados em sua geometria.
- O modelo reutiliza o mesmo motor `layoutVisibleTree` e a paleta de caixas do diagrama da tela. A largura é calculada a partir dos nomes e metadados; caixas de 39 px de altura lógica em vez das caixas de 82 px do modelo fiel detalhado. Espaçamento horizontal de 14 px e vertical de 4 px em vez de 40 e 12 px. Fontes nominais de 14 px para o nome (10,5 pt no PDF a escala 1) e 10,5 px para metadados (7,875 pt). As descrições extensas não são repetidas nas caixas compactas; o leiaute MOC mantém descrições e observações e o modelo fiel detalhado continua disponível.
- Ordenação em profundidade por ramo: tenta manter uma modalidade completa na mesma folha quando couber, divide apenas ramos grandes, mantém a ordem de leitura e referencia o fragmento do pai quando uma aresta cruza a paginação. Componentes independentes são posicionados lado a lado, quando cabem, utilizando as mesmas conexões locais do motor gráfico. Não são inventados vínculos por ancestrais omitidos.
- A seleção é única e estrita: cada registro selecionado aparece uma única vez na seção gráfica compacta; referências F de continuação não são novas caixas. As referências indicam o fragmento do pai e seu ID documental, além da faixa de fragmentos de filhos; a identificação completa é consultável no MOC. A referência F é ao fragmento, não necessariamente ao número da página física, pois fragmentos curtos podem compartilhar página.
- Quando o conteúdo é **Ambos** e o novo formato é selecionado, não se repete o mapa hierárquico opcional idêntico; há uma explicação na prévia. Para **Leiaute do MOC** sozinho, o mapa compacto continua opcional e funciona normalmente. O comportamento dos outros formatos foi preservado.
- A prévia e o PDF direto utilizam os mesmos SVGs e a mesma paginação física, com verificações de ambos os renderizadores. O PDF continua vetorial; nenhuma captura raster é usada.
- Versão/cache atualizados, HTML online/offline reconstruídos e novo teste integrado ao workflow `validar.yml`.

## 3. Comparação controlada com a seleção enviada

Reproduzida no navegador a seleção de 334 registros (det, ICMS com seus descendentes e grupo NB de ICMS previsto no pagamento antecipado). A comparação por multiconjunto de ID documental e nome de campo entre o mapa original e o diagrama compacto confirmou os mesmos 334 registros, incluindo repetições legítimas de IDs. Configuração A4 paisagem, 12 mm, 10 pt, conteúdo Ambos, mapa marcado e ajuste otimizado. A referência antiga foi também reexecutada com a mesma configuração na mesma base, produzindo as mesmas 92 páginas.

| Seção | RC3 / modelo horizontal anterior | RC4 / compacto |
|---|---:|---:|
| Diagrama XML | 41 | 17 |
| Mapa redundante | 26 | 0 |
| Leiaute do MOC | 25 | 25 |
| Total | 92 | 42 |
| Registros primários no diagrama | 334 | 334 |

Redução de 50 páginas (54,35%) no relatório combinado; redução de 24 páginas (58,54%) na seção gráfica isoladamente. A densidade passa de 6–10 para 12–28 registros por fragmento (média 19,65). A primeira página mantém o ICMS00 completo com o ramo FCP, e a segunda mostra ICMS02 e ICMS10 lado a lado, com as continuações identificadas. O teste de seleção reproduzida não depende de quantidades fixas para futuras atualizações: compara a nova paginação com a anterior na mesma base.

## 4. Testes executados

- 126 testes Python do workflow passaram; 15 suítes JavaScript e os demais comandos de sintaxe/auditoria (21 comandos Node no total) passaram. `prepare_release.py` e `release_gate.py` passaram localmente.
- Sete suites anteriores de navegador passaram: desempenho, saúde do monitoramento, navegação, seleção estrita, impressão horizontal antiga, proteção de versões do PDF e modelo fiel detalhado RC3.
- Nova suíte de navegador: oito cenários reais, paridade das chaves selecionadas, cada aresta direta preservada como ligação local ou referência de continuação, ausência de caixas extras, nomes completos, ausência de interseções de caixas, páginas não vazias, PDF sem imagens, texto dentro da folha, contagem prévia/PDF idêntica. A cor institucional do modelo compacto é comparada à tela em uma seleção pequena. O teste histórico de 335 registros do ICMS passou.

| Cenário | Papel | Registros | Fragmentos compactos | Páginas PDF |
|---|---|---:|---:|---:|
| Pequena seleção | A4 paisagem | 5 | 1 | 1 |
| Mapa + MOC | A4 retrato | 5 | 1 | 2 |
| Caso real reproduzido, ambos | A4 paisagem | 334 | 17 | 42 |
| ICMS completo, só diagrama | A3 paisagem | 333 | 10 | 10 |
| IBS/CBS, 12 pt, preto e branco | A3 retrato | 172 | 7 | 5 |
| NF-e/NFC-e integral, só diagrama | A4 paisagem | 1.168 | 61 | 61 |
| DC-e | A4 paisagem | 24 | 2 | 2 |
| CT-e | A3 paisagem | 24 | 2 | 2 |

Inspeção visual de páginas representativas do PDF original e novo foi feita com PyMuPDF. No novo exemplo completo, 42 páginas e nenhum objeto de imagem. O PDF de exemplo entregue separadamente foi gerado pelo próprio aplicativo no Chromium, não redesenhado em outro software.

## 5. Arquivos e preservação

Alterados: `public/app.js`, `public/index.html`, `public/pdf-export.js` (somente versão do exportador), `public/EXPLORADOR_OFFLINE_COMPLETO.html`, `public/data/saude_monitoramento.json` (manifesto derivado), `.github/workflows/validar.yml`, `VERSION`, `README.md`, `CHANGELOG.md`, `ARQUIVOS_SHA256.txt`. Novo: `tests/test_browser_compact_print_v240rc4.py` e este relatório. Todos os demais arquivos da base preservados byte a byte, inclusive catálogos, históricos, XSD, `diagram-state.js` e `selection.js`.

## 6. Instalação e uso

Aplicar o incremental sobre a V2.4.0 RC3, respeitando a estrutura de diretórios. Se o monitoramento atualizou o catálogo após o snapshot da RC3, executar `python scripts/prepare_release.py` para regenerar os artefatos com os dados atuais. Verificar GitHub Actions e Ctrl+F5. Na Central de Impressão: escolher **Árvore XML — Compacta por ramos (recomendado)**, preferencialmente A4 ou A3 paisagem. Escolher Diagrama XML para somente a árvore, ou Ambos para árvore mais tabela. Para obter a seção “Estrutura hierárquica dos registros selecionados” junto ao MOC, selecionar Leiaute do MOC e marcar Incluir mapa hierárquico. O modelo detalhado anterior continua disponível.

## 7. Limitações e decisões

Não foi implementado papel gigante personalizado; em A4, diagramas muito extensos exigem divisão em páginas para conservar a legibilidade. Descrições não aparecem nas caixas compactas por decisão de densidade, mas permanecem no MOC e na opção detalhada. As referências de continuação são textuais, sem ligação vetorial entre folhas físicas. Componentes sem pai selecionado permanecem independentes, não são adicionados ancestrais para completar o desenho. O número de páginas varia conforme seleção, catálogo, papel, fonte, margens e perfil de paginação. A redução de 92 para 42 é resultado do caso testado, não garantia universal. Nenhuma alteração fiscal, nova certificação XSD, impressão física ou publicação remota foi realizada. Os testes foram locais, em Chromium. A nova suite está no GitHub Actions, mas sua execução remota depende da instalação.
