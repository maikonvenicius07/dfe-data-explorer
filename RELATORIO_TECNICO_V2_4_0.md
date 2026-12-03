# DF-e Data Explorer — V2.4.0-rc.1

**Data:** 03/12/2026. **Base:** `DF-e_Data_Explorer_V2.3.53_COMPLETO.zip` (522 arquivos, VERSION 2.3.53-beta.1). Escopo: consolidação da versão candidata à estabilidade, sem mudanças de semântica fiscal. O manifesto de integridade da base foi conferido sem divergências.

## 1. Diagnóstico e decisões

- A versão anterior tinha o cabeçalho principal do README ainda identificado como V2.3.49-beta.1, apesar de VERSION indicar 2.3.53-beta.1. Corrigida a identificação atual no README, histórico, HTML, JS e PDF, preservando as entradas históricas.
- A preparação anterior verificava o seed inicial NF-e e a coerência de parte dos arquivos, mas não tinha um verificador integrado somente leitura para confirmar que todos os catálogos e código embutido no HTML offline correspondem ao conjunto online. A nova rotina `scripts/release_gate.py` valida os 14 catálogos, identidade/contagem, registro de documentos, seeds NF-e/DC-e, histórico comum, código e CSS offline, versão do PDF, diagnósticos embutidos, manifesto e hashes dos insumos do manifesto. Comparação de conteúdo JSON, não apenas contagem de registros; nenhuma consulta externa. Não é um validador fiscal completo nem uma assinatura criptográfica de origem.
- `prepare_release.py` executa o verificador ao final da regeneração. Os fluxos de importação/monitoramento existentes que chamam essa preparação passam a utilizar a verificação. Falha bloqueia a preparação com saída não zero. A rotina também pode ser chamada de forma independente para verificar os artefatos sem modificar arquivos.
- O cabeçalho visível informa a versão candidata completa. A interface de atualizações e o comprovante Pages conferem também o sufixo da versão, evitando aceitar um diagnóstico/comprovante de outra candidata com o mesmo número principal. As chaves de cache de assets e o rodapé do PDF permanecem com a versão numérica, de acordo com a convenção existente.
- O workflow Pages em modo GitHub Actions agora instala dependências e executa testes críticos de release, seleção integrada, catálogo vivo e auditoria documental antes de criar o artefato. O comprovante pós-deploy existente foi mantido. O modelo de workflow na raiz estava defasado e foi alinhado com o efetivamente ativo. A publicação por branch continua fora da verificação personalizada; não foi alterada a configuração remota.
- `validar.yml` inclui o teste do verificador e um job Chromium separado com regressões de seleção, navegação, monitoramento, 14 catálogos e impressão A4/A3. Não há dependência automática entre esse job e o workflow Pages; aprovar os dois jobs antes de liberar a branch é parte da homologação. Os workflows foram editados localmente, não executados no GitHub nesta sessão.
- `docs/HOMOLOGACAO_V2_4_0.md` reúne passos de atualização, testes de produção, critérios pendentes e reversão sem perda de dados.
- Decisão: usar `2.4.0-rc.1`, não `2.4.0` estável, porque não houve homologação no ambiente público, cobertura integral dos XSD ou validação das divergências fiscais. Não foram adicionadas funcionalidades de negócio.

## 2. Evidências e testes

| Verificação | Resultado |
|---|---|
| Integridade do pacote anterior | Manifesto sem diferenças |
| Preparação e release gate | Aprovado; 14 catálogos coerentes, 10 famílias XSD identificadas |
| Python (24 módulos do workflow, incluindo testes de release) | 122 testes aprovados |
| JavaScript | 15 suítes passaram; 2 auditorias CLI concluídas com código 0 |
| Sintaxe | app.js, documents.js, selection.js, diagram-state.js, pdf-export.js sem erros |
| Chromium: desempenho e multidocumento | 14 catálogos, preservação de seleção, caches e invalidação |
| Chromium: saúde do monitor | 24 estados, bytes reais com transporte simulado, bloqueio/restauração após divergência de hash; também repetido após mudança da versão completa, incluindo rejeição de sufixo incorreto |
| Chromium: navegação | Zoom sem reconstrução de nós, teclado, tela cheia, pesquisa paginada, PDF e viewport mobile |
| Chromium: seleção estrita | ICMS isolado, 335 registros autorizados, PDF real, três formatos diagramáticos + integrado, filtros, cinco áreas, remoção e limpeza |
| Chromium: impressão horizontal | 177 registros em A4/A3, retrato/paisagem; nenhum registro primário repetido nem ancestral não selecionado incluído; teste de sobreposição, conexões e texto do PDF aprovado |
| Chromium: revisão contextual | Filtros, paginação, evidências e exportação CSV |

As seis suítes Chromium foram executadas na candidata; após o ajuste final da comparação de sufixos, o teste específico de saúde foi repetido com sucesso. Os testes Python foram repetidos depois desse ajuste. Os resultados de navegador são locais e não representam validação de produção, impressão física, telefone físico ou auditoria de vulnerabilidades.

Matriz de impressão horizontal (177 registros, cenário real de ICMS/IBS/CBS):

| Papel | Páginas | Fragmentos |
|---|---:|---:|
| A4 retrato | 19 | 26 |
| A4 paisagem | 22 | 22 |
| A3 retrato | 10 | 10 |
| A3 paisagem | 13 | 13 |

Menor fonte estimada de nomes nesse cenário: 10,75 pt. Quantidade de páginas depende dos elementos e configurações selecionados.

## 3. Dados preservados

Dos 171 arquivos originais em `data/` e `public/data/`, 170 são byte a byte idênticos à base. Só o manifesto derivado `public/data/saude_monitoramento.json` mudou para identificar a candidata. Catálogos, históricos, snapshots, XSD e auditorias anteriores não foram modificados. NF-e/NFC-e: 1.201 registros brutos, 1.168 consultáveis, 1.103 elegíveis; 1.003 correspondências únicas, 100 pendências estruturais/variantes. Os 14 catálogos MOC registram sem alterações na última rodada armazenada; as dez famílias XSD permanecem parciais. Auditoria indica comparação executada sem divergência nos hashes de referência, não certificação fiscal. Não houve consulta às fontes oficiais nesta sessão.

## 4. Arquivos novos e modificados

- `.github/workflows/publicar_paginas.yml` — modificado
- `.github/workflows/validar.yml` — modificado
- `ARQUIVOS_SHA256.txt` — modificado
- `CHANGELOG.md` — modificado
- `README.md` — modificado
- `RELATORIO_TECNICO_V2_4_0.md` — novo
- `VERSION` — modificado
- `docs/HOMOLOGACAO_V2_4_0.md` — novo
- `public/EXPLORADOR_OFFLINE_COMPLETO.html` — modificado
- `public/app.js` — modificado
- `public/data/saude_monitoramento.json` — modificado
- `public/index.html` — modificado
- `public/pdf-export.js` — modificado
- `publicar_paginas.yml` — modificado
- `scripts/prepare_release.py` — modificado
- `scripts/publication_receipt.py` — modificado
- `scripts/release_gate.py` — novo
- `tests/test_browser_monitor_health_v2352.py` — modificado
- `tests/test_release_gate_v240.py` — novo

## 5. Atualização e limites

Usar o ZIP incremental sobre a base V2.3.53-beta.1. Se o repositório tiver dados mais novos, preservá-los e regenerar os arquivos derivados antes de validar. O ZIP completo é uma alternativa para instalação local ou recuperação, não deve substituir dados monitorados mais recentes. Leia `docs/HOMOLOGACAO_V2_4_0.md`. Após publicar, conferir o comprovante e os dois jobs de validação. O pacote entregue não foi implantado no GitHub ou Render.

Não se considera concluída a revisão de cobertura/ vigência dos XSD, dos 100 registros pendentes, do servidor legado Render, nem dos testes em dispositivos/impressoras físicos e da segurança independente. A conclusão do planejamento de desenvolvimento não implica certificação fiscal ou estabilidade em produção. A promoção definitiva para V2.4.0 dependerá da homologação e do tratamento explícito dessas pendências.
