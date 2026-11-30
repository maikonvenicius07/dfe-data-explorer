# DF-e DATA EXPLORER — V2.3.35-beta.1

## Base e diagnóstico real
Base: `dfe-data-explorer-main (2)(2).zip`, VERSION 2.3.33-beta.1, atualizado pelo monitor do MOC. A V2.3.34 anterior foi integrada sobre esta base (não sobre o ZIP antigo), sem substituir os dados fiscais, históricos ou os ZIPs monitorados. Catálogo NF-e: NT 2026.008 v.1.01, 1.201 linhas brutas e 1.198 projetadas; 2 ramos sem pai resolvido e 5 avisos diretos. A auditoria de grafo não encontrou ciclos; os XPath dos registros avisados permanecem nulos. A referência nacional de schemas indica 010h v.1.03, publicado em 13/11/2026. Fontes: https://www.nfe.fazenda.gov.br/portal/listaConteudo.aspx?tipoConteudo=BMPFMBoln3w%3D ; https://dfe-portal.svrs.rs.gov.br/NFe/Documentos . O estado real do monitor NF-e (30/11/2026 18:18:02 UTC) mostra 28 publicações, zero links diretos, zero pacotes armazenados e loop HTTP 302 no Portal Nacional. O ambiente local não resolveu o domínio via curl. Não há ZIP NF-e no material recebido; há ZIPs de outras famílias, que não são substitutos. Não foi concluída a auditoria XSD real e não se afirma a vigência ou integridade fiscal do catálogo.

## Implementação
- Incorporação dos arquivos da V2.3.34, com versão 2.3.35 sincronizada no HTML, app.js, PDF e offline; rebuild a partir do catálogo atual do usuário.
- `scripts/nfe_xsd_audit.py`: acrescenta diagnóstico do monitor e fila de revisão por chave estável dos avisos, com candidatos por caminho, arquivo, linha, namespace e cardinalidade quando disponíveis. Candidatos não são correções. A referência MOC incompatível com o pacote-alvo bloqueia a comparação, inclusive manual. Relatório real inicial: aguardando-pacote, sem validação.
- `public/app.js`: tabela de revisão dentro do painel existente, estados de espera/falha/resultado, diagnóstico de aquisição e exportação JSON também no offline. Mantida verificação do hash do catálogo no HTTP e da referência de origem no offline.
- `.github/workflows/auditar_xsd_nfe.yml`: execução independente manual ou por push do ZIP na localização exata, sem recolher MOC ou XSD das outras famílias; mesmo grupo de concorrência do monitor, usa checkout main, publica somente o JSON da auditoria, rejeita push concorrente (sem rebase), guarda o artefato de diagnóstico e indica falha se não concluir. A publicação é solicitada explicitamente; o workflow de Pages já recompõe o HTML offline. Não executado remotamente. Removido gatilho de ZIP manual do workflow geral para evitar duas coletas por esse push. Rotina diária continua executando auditoria.
- `data/xsd_manual/nfe/README.md`: instruções de obtenção e envio. Não contém pacote de exemplo.

## Pendências reais (sem candidato XSD disponível)
- N26b vICMSSubstituto, ordem 245.20b: vínculo provisório ICMSST.
- UB90 gIBSMonoAdValorem: autorreferência documental, vínculo provisório.
- UB109 gCredPresIBSZFM: pai UB14a não resolvido.
- VA05 obsFisco: pai VA01 não resolvido.
- ZZ01 Signature: posição no XSD a confirmar.

## Testes executados
80 testes Python aprovados (sequência CI + quatro novos testes); cinco suítes JavaScript passaram e auditoria do catálogo real confirmou 1.198 registros projetados e cinco avisos sem ciclos. A suíte histórica de NF-e valida o fixture de 1.191 registros; não confundir com o snapshot atual. Teste Chromium com HTML embutido: cinco seleções, PDFs MOC 2 páginas, diagrama 5, ambos 7, troca DC-e, zero erros JavaScript. Teste do painel com set_content forçando apenas as condições de modo offline no harness: cinco avisos, exportação JSON idêntica, zero erros JS. Tentativa de navegação HTTPS interceptada bloqueada por política do navegador; carregamento HTTP e hash em HTTPS não foram testados integralmente. Os testes XSD novos utilizam fixtures, não o pacote oficial. Não houve execução remota de Actions nem publicação, nem validação integral dos demais catálogos por XSD.

## Instalação e próxima etapa
1. Aplicar o incremental sobre o snapshot V2.3.33 enviado; contém também a incorporação da V2.3.34. Se já houver V2.3.34 instalada, conferir os dados atuais antes de substituir HTMLs e diagnóstico. Não contém catálogos fiscais nem ZIPs monitorados; o diagnóstico inicial e os HTMLs são derivados deste snapshot. O workflow recompõe os HTMLs com o catálogo vigente.
2. No Portal Nacional da NF-e > Documentos > Esquemas XML, baixar o ZIP 010h v.1.03. Enviar aqui ou colocar no repositório em `data/xsd_manual/nfe/010h_v1.03.zip`, sem extrair. Ação Auditar XSD NF-e na branch main. Pode executar manualmente também. A procedência do arquivo manual não é certificada pelo auditor; conferir a fonte e vigência. Não enviar XML de contribuintes.
3. Acessar Actions > Auditar XSD NF-e > execução > artefato auditoria-xsd-nfe, ou Central de Atualizações após publicação. Se a referência do MOC mudar, revisar o alvo do auditor antes de executar. Não há correção automática; a próxima etapa exige revisar resultados do pacote real.

## Arquivos novos ou alterados (mais manifesto SHA-256)
- `.github/workflows/auditar_xsd_nfe.yml`
- `.github/workflows/importar_documentos.yml`
- `.github/workflows/validar.yml`
- `CHANGELOG.md`
- `COPIAR_PARA_WORKFLOW_GITHUB.txt`
- `README.md`
- `RELATORIO_TECNICO_V2_3_34.md`
- `RELATORIO_TECNICO_V2_3_35.md`
- `VERSION`
- `data/xsd_manual/nfe/README.md`
- `public/EXPLORADOR_OFFLINE_COMPLETO.html`
- `public/app.js`
- `public/data/auditoria_xsd_nfe.json`
- `public/index.html`
- `public/pdf-export.js`
- `scripts/build_offline.py`
- `scripts/nfe_xsd_audit.py`
- `scripts/publication_receipt.py`
- `tests/test_browser_nfe_xsd_v2334.py`
- `tests/test_browser_xsd_review_v2335.py`
- `tests/test_nfe_xsd_audit_v2334.py`
- `tests/test_publication_receipt_v2326.py`
- `tests/test_xsd_review_v2335.py`
