# DF-e Data Explorer — V2.4.0-rc.2

Data: 03/12/2026. Base: `dfe-data-explorer-main (8).zip`, V2.4.0-rc.1, 538 arquivos, ZIP íntegro.

## 1. Diagnóstico reproduzido

A execução inicial de `python scripts/release_gate.py` no ZIP recebido retornou `Liberação técnica bloqueada: Registro de documentos divergente`. A comparação dos arquivos mostrou que o monitoramento mais recente (02/12/2026, 18:27:23 UTC) havia atualizado CT-e e CT-e OS, mas o HTML continha um registro de catálogos anterior. O CT-e passou de 978 para 986 registros; o CT-e OS manteve 314 registros, com alteração no hash de origem. O manifesto de saúde ainda indicava a rodada de 15:02:47 UTC; os hashes de `monitoramento.json`, `xsd_monitoramento.json` e `auditoria_xsd_nfe.json` não correspondiam aos bytes recebidos. A origem exata da substituição de arquivos gerados no repositório não foi verificada; o padrão é compatível com sobreposição de artefatos de uma versão anterior sobre dados atualizados pelo monitoramento.

Também foram identificadas duas fragilidades no código: o cache dos recursos CSS/JS e a proteção do PDF usavam apenas `2.4.0`, sem distinguir RCs; e a etapa final do workflow de monitoramento não considerava `steps.xsd.outputs.partial`. O build Render não regenerava os artefatos estáticos antes de iniciar.

## 2. Correções

- Reconstrução do registro de catálogos, HTML online/offline e manifesto SHA-256 usando os dados do ZIP recebido. A validação de liberação agora passa para os 14 catálogos, com 5.866 registros brutos no total.
- Identificação completa `2.4.0-rc.2` no HTML, nos parâmetros de cache CSS/JS e na identificação do PDF. O aplicativo bloqueia o motor PDF incompatível, inclusive quando a versão base é a mesma. O nome do PDF e o cabeçalho/rodapé exibem a versão candidata completa.
- A preparação e a validação de liberação exigem a versão completa dos assets e do PDF. A validação não altera catálogos.
- O workflow de atualização sinaliza cobertura XSD parcial como pendência no resultado final, depois de registrar dados e solicitar a publicação; não descarta os dados válidos. Mantida a cópia de instalação manual do workflow idêntica ao arquivo real.
- O build Render passa a executar `prepare_release.py`. Isso melhora a consistência do pacote de partida, mas não consolida as atualizações administrativas do servidor legado.
- Novos testes de regressão de artefatos desatualizados, versão do cache, sinalização de coleta parcial e proteção do PDF. Validação crítica integrada aos workflows.

## 3. Evidências e validação

- Validação de liberação: aprovada (14 catálogos, 10 famílias XSD; auditoria NF-e correspondente ao pacote armazenado).
- 126 testes Python do workflow `validar.yml`, incluindo quatro novos testes: aprovados (21,97 s).
- 15 suítes JavaScript, quatro verificações `node --check` e auditoria hierárquica do workflow: comandos concluídos com código 0.
- Seis roteiros de Chromium: aprovados (desempenho/14 catálogos, saúde do monitoramento com transporte simulado, navegação, seleção estrita, matriz de impressão e proteção específica da RC).
- Impressão estrita: 335 registros, incluindo regressão do caso anteriormente relatado; matriz com 177 registros: A4 retrato 19 páginas, A4 paisagem 22, A3 retrato 10, A3 paisagem 13. O teste de proteção do motor PDF bloqueou a RC antiga e gerou PDF real da RC atual após restaurá-la.
- Uma tentativa de executar indiscriminadamente `pytest` sobre testes históricos, antes da correção, encontrou sete erros de coleta decorrentes de roteiros antigos de interface executados no nível do módulo (seletores e expectativas de navegação antigos). Esses roteiros não fazem parte do workflow atual e não foram homologados nem reescritos; a suíte atual foi executada separadamente. Não se declara aprovação de todos os testes históricos.
- Os 183 arquivos de dados do ZIP foram comparados byte a byte: 182 permanecem idênticos; somente o manifesto derivado `public/data/saude_monitoramento.json` foi regenerado. Catálogos, XSD, snapshots e auditoria fiscal original preservados. Nenhuma correção fiscal por aproximação de nomes.

## 4. Atualização do GitHub

Use o incremental sobre a base enviada. Caso o monitoramento tenha atualizado catálogos desde o download, mantenha os dados mais recentes e execute `python scripts/prepare_release.py` antes de publicar ou fazer commit dos artefatos derivados. Não use o ZIP completo para reverter dados mais recentes. A execução regenerará `public/index.html`, `public/EXPLORADOR_OFFLINE_COMPLETO.html` e `public/data/saude_monitoramento.json` com a base atual. Para a publicação verificada, configure Pages com GitHub Actions e confirme o workflow de publicação; recarregue com Ctrl+F5. O ZIP contém `ARQUIVOS_SHA256.txt` referente ao snapshot entregue, não a futuras rodadas automáticas.

## 5. Limitações

Não houve acesso a fontes fiscais externas, nova publicação GitHub, teste físico de celular/impressora, teste de produção Render ou auditoria independente de segurança. As dez famílias XSD seguem com cobertura parcial registrada no ZIP. A comparação estrutural NF-e do pacote armazenado não certifica vigência fiscal. A RC2 é candidata à estabilidade, não versão definitivamente homologada. A correção é específica às falhas comprovadas, não garantia de inexistência de outros erros.

## 6. Arquivos modificados ou criados

- `.github/workflows/importar_documentos.yml`
- `.github/workflows/publicar_paginas.yml`
- `.github/workflows/validar.yml`
- `ARQUIVOS_SHA256.txt`
- `CHANGELOG.md`
- `COPIAR_PARA_WORKFLOW_GITHUB.txt`
- `README.md`
- `RELATORIO_TECNICO_V2_4_0_RC2.md`
- `VERSION`
- `public/EXPLORADOR_OFFLINE_COMPLETO.html`
- `public/app.js`
- `public/data/saude_monitoramento.json`
- `public/index.html`
- `public/pdf-export.js`
- `publicar_paginas.yml`
- `render.yaml`
- `scripts/prepare_release.py`
- `scripts/release_gate.py`
- `tests/test_browser_hotfix_v240rc2.py`
- `tests/test_context_review_v2351.py`
- `tests/test_hotfix_v240rc2.py`
- `tests/test_release_v2324.py`
