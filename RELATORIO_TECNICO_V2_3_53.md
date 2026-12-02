# DF-e Data Explorer — V2.3.53-beta.1

Data: 02/12/2026. Base exclusiva: `dfe-data-explorer-main (7)(1).zip` (518 arquivos, VERSION 2.3.52-beta.1). Escopo: desempenho, segurança e regressão, preparação para V2.4.0. Sem alteração da semântica fiscal.

## Diagnóstico e decisões técnicas

- A normalização montava duas instâncias equivalentes de DiagramState. Agora a mesma instância fornece as ligações e os estados de expansão. A seleção independente continua usando seu motor existente.
- A pesquisa e a geração das opções de grupos varriam repetidamente a coleção. Índices de grupos e nomes são reconstruídos uma vez por normalização; os valores de pesquisa em minúsculas são calculados sob demanda e armazenados em WeakMap. Preservadas a ordem, a correspondência por campo e as regras de pesquisa anteriores. Não são armazenados resultados de seleção nos índices.
- As auditorias tributária e documental consolidadas eram recalculadas a cada filtro. São agora reutilizadas até a próxima normalização; a revisão e os filtros continuam independentes da seleção. O JSON offline é interpretado uma vez por sessão, sob demanda, e não a cada troca de documento. A memória pode crescer ao manter esse JSON em cache; não foi feita medição de heap.
- A lista de diferenças de eventos XSD agora respeita o limite de 100 anunciado na interface. O histórico integral permanece no repositório.
- Importação JSON manual: limite de 16 MiB antes de ler, limite de 20.000 registros na validação de catálogos, validação de objetos e campos estruturais básicos, metadados e grupos. Os limites são decisões técnicas conservadoras e devem ser revistos caso futuros catálogos os excedam. Isso não certifica o conteúdo fiscal nem constitui um validador completo de JSON Schema. A mesma validação estrutural é aplicada ao carregamento normal de catálogos.
- Exportação CSV: neutralização de prefixos de fórmulas, inclusive após espaços, e caracteres de controle iniciais. Presets: mapa sem protótipo, descarte de entradas locais com listas de chaves inválidas.
- Servidor opcional Render: bloqueio de listagem de diretórios, verificação de caminho resolvido dentro da pasta pública, cabeçalhos nosniff, SAMEORIGIN e no-referrer. Comparação do token em bytes (evita exceções com entradas não ASCII), trava não bloqueante por processo para atualizar (HTTP 409 se já em curso) e liberação em finally. Não é uma trava distribuída entre processos; não substitui HTTPS, controle de acesso da infraestrutura ou auditoria de segurança abrangente.
- Monitor XSD: tratamento de ValueError em URLs malformadas e montagem de links; uma URL inválida deixa de interromper a extração dos demais links. Mantida a lista de hosts autorizados, HTTPS e demais restrições; não há tentativa de adivinhar tokens.
- Versão online, offline, cabeçalho de PDF e manifesto atualizados juntos com prepare_release.py. O manifesto registra comparação executada sem inconsistências de hash para o snapshot recebido; isso não certifica vigência fiscal.

## Arquivos alterados/criados

- `VERSION`, `README.md`, `CHANGELOG.md`, `ARQUIVOS_SHA256.txt`, este relatório: identificação, documentação e integridade.
- `public/app.js`, `public/documents.js`: índices, caches, importação, exportação e presets.
- `public/index.html`, `public/pdf-export.js`, `public/EXPLORADOR_OFFLINE_COMPLETO.html`: identificação e artefatos de execução/impressão.
- `public/data/saude_monitoramento.json`: manifesto regenerado para a versão nova.
- `scripts/serve.py`, `scripts/monitor_xsd.py`: proteção e tratamento de entradas inválidas.
- `.github/workflows/validar.yml`: inclusão dos novos testes Python e JS no CI.
- `tests/test_hardening_v2353.py`, `tests/test_catalog_guard_v2353.js`, `tests/test_browser_performance_v2353.py`: testes adicionais.

## Validação realizada neste ambiente

| Teste | Resultado |
|---|---|
| Python: 23 módulos listados no workflow validar.yml | 114 testes passaram |
| JavaScript: suites do workflow | 15 passaram, inclusive guard de catálogo |
| Sintaxe JS | app, documents, selection, diagram-state e pdf-export sem erros |
| Auditorias CLI NF-e | audit_nfe_hierarchy.js e audit_nfe_final.js concluídas com código 0 |
| Servidor HTTP local | 4 testes novos passaram: autenticação, bloqueio de simultaneidade, recuperação, cabeçalhos, caminhos e URLs |
| Chromium: revisão contextual v2351 | Filtros, paginação, evidências, CSV; aprovado |
| Chromium: saúde v2352 | Hashes reais, transporte simulado, bloqueio e restauração; aprovado |
| Chromium: navegação v2347 | Zoom sem substituir nós, teclado, tela cheia, pesquisa paginada, PDF e viewport mobile; aprovado |
| Chromium: seleção estrita v2337 | ICMS isolado, 335 registros, PDFs horizontal/vertical/compacto e integrado, 5 áreas, filtros, remoção e limpeza; aprovado |
| Chromium: performance v2353 | 14 catálogos reais offline, reutilização dos caches, invalidação e restauração da seleção NF-e; aprovado |

A redução comprovada é de duas para uma instância explícita de DiagramState na normalização e a reutilização dos resultados de auditoria entre filtros. O teste no navegador verifica a identidade dos caches e a invalidação por catálogo. Não foi executado benchmark comparativo de latência, CPU ou heap; não há promessa de ganho percentual de tempo ou memória. Os testes de navegador foram locais, incluindo HTML offline e transporte simulado onde indicado. Não houve teste em telefone físico, impressão física ou implantação no GitHub/Render.

## Preservação de dados e limitações

171 arquivos originais em data/ e public/data/: 170 idênticos byte a byte; somente o manifesto derivado `public/data/saude_monitoramento.json` foi regenerado. Todos os catálogos, snapshots, pacotes XSD, históricos e auditorias fiscais anteriores preservados. A contagem do catálogo NF-e/NFC-e continua 1.201 registros brutos; a auditoria CLI do catálogo corrente registra 1.168 consultáveis e 1.103 elegíveis. Não houve coleta externa nesta execução. As pendências documentais, de vigência e cobertura dos XSD continuam abertas. A proteção do servidor legado é parcial, não uma consolidação integral com GitHub Pages. Não foram reexecutados todos os testes históricos do repositório, a matriz completa A4/A3 nem uma auditoria independente de dependências/CVE. O CI novo inclui os testes de segurança Python e o guard JavaScript; a suíte Chromium adicional é executável manualmente.

## Atualização

Aplicar o incremental sobre o ZIP base V2.3.52-beta.1 recebido nesta conversa, substituindo os arquivos de mesmo caminho e mantendo as demais pastas. Alternativamente, usar o pacote completo. Antes de publicar, verificar o manifesto de arquivos, executar `python scripts/prepare_release.py` e o workflow `validar.yml`. Não sobrescrever catálogos que tenham sido atualizados posteriormente pelo monitor: se houver alterações concorrentes no GitHub, reaplicar as mudanças de código, preservar a base mais nova e regenerar os artefatos e o manifesto.

## Próxima etapa

V2.4.0: consolidação candidata à estabilidade, sujeita à aprovação de testes em produção, confirmação de publicação, cobertura XSD e revisão das pendências fiscais. Não classificar automaticamente o software como fiscalmente certificado.
