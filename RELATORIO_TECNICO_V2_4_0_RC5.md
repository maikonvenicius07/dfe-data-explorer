# DF-e Data Explorer — V2.4.0 RC5

## Objetivo e base
Base: ZIP completo RC4 entregue anteriormente. As duas imagens fornecidas mostram 334 registros marcados, mas somente o ramo ICMS aberto e as modalidades recolhidas. O problema é que imprimir todos os marcados expande os descendentes no papel, embora a tela mostre uma visão sintética.

## Implementação
Nova opção em Central de Impressão > Configurações avançadas > Diagrama para papel: **Árvore XML — Visão atual da tela (ramos recolhidos)**. O padrão anterior permanece disponível e continua selecionado por padrão, para evitar omissão involuntária de registros na impressão completa.

- Interseção da projeção visível (`diagramSubset`) com a seleção explícita; respeita a expansão e o foco/filtro do diagrama. Não modifica seleção nem grafo. Não significa somente a parte que cabe no viewport: inclui toda a árvore aberta, mesmo fora da rolagem.
- Reutilização do motor `layoutVisibleTree`: caixas horizontais, linhas ortogonais, cor por categoria e metadados compactos. Referências ancestrais presentes na tela são tracejadas e contêm apenas a tag e a indicação de referência não marcada. Elas não têm chave de registro de impressão, nem descrição ou dados fiscais adicionais. Não são adicionadas à seleção ou à tabela MOC.
- Dimensionamento para A4/A3 com margem e fonte configuradas. Se a visão não couber respeitando mínimo nominal de 8 pt nos títulos, o sistema usa o modelo compacto paginado para os marcados visíveis, sem caixas de referência adicionais. Não força uma página ilegível. A geometria é adaptada, não reprodução literal do zoom/viewport ou da orientação vertical da tela.
- O cabeçalho e a prévia informam o número de marcados visíveis e de marcados fora da visão. A opção **Ambos** preserva independentemente o escopo da tabela MOC, que pode incluir todos os marcados. A opção de mapa adicional usa a mesma visão quando solicitada, evitando duplicação se o diagrama já estiver presente.
- O modelo compacto da RC4 e o modelo detalhado da RC3 permanecem disponíveis.

## Reprodução do cenário do usuário
Selecionados: `det` + `ICMS` e descendentes (334 registros). Abrir os ancestrais de ICMS e ICMS; manter as modalidades recolhidas. Resultado: 24 registros visíveis marcados (det, ICMS e 22 modalidades) + 3 referências (NFe, infNFe, imposto); 310 selecionados fora da visão, preservados. A4 paisagem, fonte selecionada 10 pt, margens 12 mm, conteúdo Diagrama XML: uma página vetorial. A amostra é um PDF real do aplicativo, não uma captura de tela. O relatório completo RC4 (42 páginas, ambas as seções) não é equivalente à visão geral de uma página: contém os detalhes que estão recolhidos na visão geral.

## Testes executados localmente
- 126 testes Python do workflow, todos aprovados.
- 15 suítes JS, 4 verificações de sintaxe JS e 2 scripts de auditoria do workflow, todos concluídos com código 0.
- Nova suíte Chromium: seleção de 334 registros, 24 visíveis, 3 referências, PDF A4 paisagem em uma página e igualdade com prévia; nomes pesquisáveis e ausência de imagens raster; mapa no MOC com tabela completa; A4 retrato com igualdade de contagens; reabrir ICMS00 sem alterar seleção; retornar ao compacto completo; visão vazia desabilita download sem desmarcar.
- Regressão Chromium RC3: 7 cenários de impressão, incluindo NF-e integral (1.168 registros), ICMS, IBS/CBS, DC-e e CT-e.
- Regressão Chromium RC4: 8 cenários, incluindo reprodução do relatório de 334 registros (42 páginas / 17 do diagrama), NF-e integral, ICMS, IBS/CBS, DC-e e CT-e.
- Regressão seleção estrita V2.3.37.1: registros pais não adicionados aos modelos antigos; seleção individual, coletiva, atributos, filtros, expansão e sincronização.
- `prepare_release.py` e gate de consistência concluídos. Novo teste adicionado ao workflow remoto, ainda não executado no GitHub.

## Arquivos alterados
`public/app.js`, `public/index.html`, `public/pdf-export.js` (identificação de versão), `public/EXPLORADOR_OFFLINE_COMPLETO.html`, `public/data/saude_monitoramento.json` (manifesto de versão regenerado), `VERSION`, `README.md`, `CHANGELOG.md`, `.github/workflows/validar.yml`, `tests/test_browser_screen_view_v240rc5.py` (novo), `ARQUIVOS_SHA256.txt` e este relatório (novo na raiz). Nenhum catálogo fiscal, XSD, motor de hierarquia ou seleção foi alterado. Não houve remoção de arquivos.

## Instalação e limites
Instalar incremental sobre RC4, preservar caminhos e atualizar a página. O manifesto de monitoramento é derivado do snapshot da RC4; se o monitoramento atualizar o catálogo antes da publicação, executar a preparação de release sobre o catálogo vigente. A publicação remota, impressão física e toda a suíte histórica de navegador não foram executadas nesta etapa. Não houve nova certificação fiscal. A visão geral só imprime os campos marcados e visíveis; para imprimir todos os campos marcados, escolher o modelo compacto completo ou a tabela MOC com todos os selecionados.
