# DF-e Data Explorer — V2.3.49-beta.1

**Data:** 02/12/2026. **Base:** ZIP completo V2.3.48-beta.1 entregue anteriormente. Escopo: paginação horizontal, legibilidade das colunas do MOC e regressão em A4/A3. Sem alterações de conteúdo fiscal.

## 1. Diagnóstico e decisões

A paginação horizontal anterior criava fragmentos a partir de caminhos raiz-folha. Isso repetia caminhos completos, inclusive registros já apresentados, e ocupava uma página física para cada fragmento. O cálculo de largura do MOC reservava a coluna Campo a partir de pesos fixos, com pouca adaptação aos demais conteúdos. A etapa atual não altera o grafo, a classificação documental, os mecanismos de monitoramento ou a lógica de seleção.

## 2. Implementação

- Horizontal: percorre os registros selecionados em ordem documental; adiciona somente o pai direto quando ele também estiver selecionado e a ligação exigir referência de continuação. Cada registro tem uma única ocorrência primária; as referências são tracejadas, identificadas e apontam para a parte que contém sua ocorrência principal. O detalhamento descritivo não é repetido nas referências. Não há inclusão automática de ancestrais ausentes, irmãos ou outros campos.
- Dimensionamento horizontal: respeita a largura disponível, limita níveis por fragmento, conserva conectores ortogonais, calcula altura individual de cada caixa, distribui as caixas sem sobreposição e sinaliza tag estimada abaixo de 8 pt. Fragmentos curtos de qualquer orientação podem compartilhar uma página física se couberem nas métricas HTML e PDF direto.
- MOC: distribuição das colunas por orçamento em pontos físicos e medição dos textos no canvas. As colunas de códigos e metadados têm largura ajustada ao conteúdo, com limites; Campo considera o nome e a profundidade, com recuo compacto (2,5–6 pt), reserva para controles e espaço para Descrição e Observação. Colunas ocultadas não entram no orçamento. A fonte de tags excepcionalmente longas é ajustada conforme necessário e há aviso para as abaixo de 8 pt. Mantém os nomes na horizontal e as faixas e trilhos hierárquicos. Pesos compartilhados com exportador PDF vetorial.
- Mantidos formatos vertical, compacto, integrado e tabular, navegação da prévia, seleção explícita e comandos já aprovados. HTML offline regenerado e versão de assets/rodapé sincronizada.

## 3. Validação executada

- Preparação de release offline concluída: 14 catálogos (NF-e e 13 adicionais), versão 2.3.49. Sintaxe JS aprovada. Os 36 comandos locais de validação do workflow (excluindo instalação de dependências; já disponíveis) terminaram com código 0, abrangendo 96 testes Python, 14 suítes JavaScript e verificações/auditorias CLI.
- Novo `tests/test_browser_print_v2349.py`: Chromium + PyMuPDF. 177 registros marcados de IBS/CBS, incluindo `vCBSMonoRet`, além de NCM, CFOP e modalidades de ICMS. Verificações: conjunto exatamente igual à seleção; ocorrência primária única; cada referência com filho direto no fragmento; conservação de todos os vínculos diretos selecionados; nenhuma inclusão de contexto; caixas sem sobreposição ou saída dos limites SVG; tags inteiras no PDF, texto dentro do papel, prévia e PDF com igual contagem de páginas; nenhum erro JS.

| Papel | Orientação | Fragmentos | Páginas PDF | Menor fonte estimada da tag |
|---|---|---:|---:|---:|
| A4 | Retrato | 26 | 19 | 10,75 pt |
| A4 | Paisagem | 22 | 22 | 10,75 pt |
| A3 | Retrato | 10 | 10 | 10,75 pt |
| A3 | Paisagem | 13 | 13 | 10,75 pt |

No A4 retrato, o agrupamento acomodou 26 fragmentos em 19 páginas (7 folhas a menos do que uma página por fragmento, não comparação com a versão anterior).

- `test_browser_moc_spacing_v2344_hotfix.py`: testados 24 registros com ICMS, IBS/CBS e nomes longos; viewports 1440, 768 e 390 px; os 1.168 nomes da projeção consultável atual permaneceram horizontais e dentro das células. A primeira execução interrompeu-se numa expectativa antiga de 1.192 registros, relativa a um snapshot anterior. Substituiu-se essa constante pela quantidade retornada pela projeção efetiva, mantendo a checagem de geometria de cada nome. Reteste aprovado. PDFs A4 retrato 10 pt/12 mm (4 páginas), A4 retrato 12 pt/18 mm (10), A4 paisagem (3), A3 retrato (2), A3 paisagem (2), estes últimos três com 10 pt/12 mm. Todos com tags inteiras e seleção exata na prévia e documento de origem. Botões Baixar PDF e Abrir PDF para imprimir geram bytes idênticos no cenário verificado.
- `test_browser_print_v2348.py`: regressão vertical e compacta, 28 registros, 3 páginas cada, geometria e navegação aprovadas. Atualizada apenas a expectativa de versão para leitura dinâmica do VERSION.
- `test_browser_navigation_v2347.py`: zoom sem reconstrução DOM, teclado, tela cheia, busca paginada, PDF horizontal, viewport móvel, aprovado.
- `test_browser_strict_selection_v2337_hotfix.py`: seleção estrita em três formatos, relatório integrado, regressão de 335 registros selecionados, atributos, filtros, remoção pela prévia e limpeza, aprovado. Nenhum erro JS nas cinco suítes de navegador aprovadas.
- Inspeção visual das imagens renderizadas do PDF horizontal A4 e da primeira e última páginas do MOC A4, incluindo `vCBSMonoRet`: nomes horizontais, trilhos compactos, caixas legíveis. Descrições extensas continuam exigindo mais linhas; o A4 com fonte maior e margem de 18 mm pode gerar mais páginas.
- Comparação binária com o ZIP base: os 160 arquivos de `data/` e `public/data/` permanecem idênticos, nenhum arquivo original removido. Catálogo NF-e/NFC-e de 1.201 registros brutos, 1.168 projetados como ativos no teste corrente; isso não representa nova auditoria de conformidade fiscal.

## 4. Limitações

A geometria é adaptada ao papel, não uma captura idêntica à tela. O aviso de fonte estima o tamanho da tag, não certifica toda a legibilidade. A distribuição medida de colunas não garante redução de páginas em todos os cenários. Referências selecionadas podem reaparecer quando um ramo continua, mas não são contadas como registros primários adicionais. Não se testaram exaustivamente todos os documentos, combinações de fonte, orientação, detalhe, margens e impressão física. Diferenças de fontes HTML/PDF ainda podem ocasionar aviso de paginação; Ctrl+P conserva o fluxo contínuo anterior. A versão foi testada localmente, não publicada no GitHub; sem testes em dispositivos físicos ou nova consulta aos portais fiscais. As divergências MOC/XSD e variantes de vigência continuam pendentes para a etapa de auditoria.

## 5. Arquivos

- `VERSION`, `README.md`, `CHANGELOG.md`: versão e documentação.
- `public/app.js`: paginação horizontal e colunas físicas, aviso e agrupamento de fragmentos.
- `public/index.html`, `public/pdf-export.js`, `public/EXPLORADOR_OFFLINE_COMPLETO.html`: sincronização de versão e pacote offline.
- `tests/test_browser_print_v2349.py`: nova regressão horizontal.
- `tests/test_browser_moc_spacing_v2344_hotfix.py`, `tests/test_browser_print_v2348.py`: expectativas dinâmicas de catálogo e versão.
- `RELATORIO_TECNICO_V2_3_49.md`, `ARQUIVOS_SHA256.txt`: relatório e manifesto.

## 6. Instalação

Extraia o incremental na raiz do repositório da V2.3.48-beta.1, substituindo arquivos correspondentes. Nenhum catálogo é incluído no incremental. Se os monitores atualizaram dados após a entrega, preserve os dados atuais e execute `python scripts/prepare_release.py` antes de publicar (o HTML offline e a semente precisam refletir o catálogo atual). Faça commit/push, confirme o workflow e use Ctrl+F5 após publicação. Verifique seleção e impressão de ICMS e IBS/CBS em A4/A3.

## 7. Próxima etapa proposta

V2.3.50: auditoria das divergências documentais entre MOC e XSD, incluindo evidências por caminho e versão oficial, separando correções comprovadas de pendências de vigência e vínculos ambíguos. Nenhuma atualização fiscal automática sem validação documental. O plano das cinco versões restantes continua estimativo, sujeito aos resultados da auditoria e validação em produção.
