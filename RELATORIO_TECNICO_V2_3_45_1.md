# DF-e Data Explorer — V2.3.45.1-beta.1

## Objetivo e base
Hotfix de CI, sem avançar a V2.3.46. Base: ZIP do repositório `dfe-data-explorer-main (4)(2).zip`, versão 2.3.45-beta.1 (477 arquivos). Preserva todos os catálogos, snapshots, pacotes XSD e diagnósticos em `data/` e `public/data/`, byte a byte.

## Causa confirmada
No workflow Validar código e seleção, execução [46707621176](https://github.com/maikonvenicius07/dfe-data-explorer/actions/runs/46707621176), falhou `test_online_seed_matches_real_catalog`: a seed online era de 30/11, enquanto o catálogo era de 01/12. O build anterior atualizava a seed offline, mas não a online. Após sincronizar, sete suítes históricas falhavam por assumirem números do snapshot antigo. A extração atual reconhece 24 registros adicionais riscados.

## Solução
- `validar.yml`: executa `prepare_release.py` antes dos testes de publicação; mantém as verificações existentes e acrescenta testes dinâmicos e de sincronização.
- As sete suítes históricas utilizam o snapshot já preservado de 30/11, sem flexibilizar suas asserções. Novo teste verifica o SHA-256 desse snapshot e valida tanto ele quanto o catálogo corrente: chaves, pais, raiz, ausência de históricos na seleção, paridade, projeções, auditoria e seleção estrita.
- `importar_documentos.yml`: valida o candidato e a sincronização antes de registrar dados, usa push normal sem rebase ou force (se main avançar, refazer coleta), solicita a validação explicitamente após o registro, pois commits pelo token do workflow não disparam necessariamente outros workflows. Cópia de instruções atualizada.
- `auditar_xsd_nfe.yml`: prepara os artefatos online/offline após atualização do diagnóstico, inclui-os no commit e solicita validação. Mantém push normal.
- Versão, metadados e nomes de PDF atualizados; HTML online/offline regenerados. Nenhuma mudança em motores de seleção, hierarquia, estilos ou dados fiscais. O workflow de publicação permanece intacto.

## Testes locais executados
- 93 testes Python das etapas CI, incluindo os dois novos: aprovados.
- 14 suítes JavaScript (13 existentes + 1 nova): aprovadas, inclusive as sete que falhavam com o catálogo móvel.
- Verificações de sintaxe JavaScript e preparação completa: aprovadas.
- Auditoria documental atual: ok, 10 verificações; 1.168 ativos, 34 históricos, 1.103 elegíveis XSD.
- Novo teste isolado reproduz seed defasada e confirma igualdade online/offline com o catálogo corrente. Teste verifica ordenação das etapas e ausência de rebase/force. Não simula concorrência real do GitHub.
- Snapshot histórico: 1.192 ativos, 10 históricos, 1.127 elegíveis. Catálogo atual: 1.168 ativos, 34 históricos, 1.103 elegíveis. Testes passam em ambos sem alterar os dados.

## Arquivos novos ou alterados (22)
- `.github/workflows/auditar_xsd_nfe.yml`
- `.github/workflows/importar_documentos.yml`
- `.github/workflows/validar.yml`
- `ARQUIVOS_SHA256.txt`
- `CHANGELOG.md`
- `COPIAR_PARA_WORKFLOW_GITHUB.txt`
- `README.md`
- `RELATORIO_TECNICO_V2_3_45_1.md`
- `VERSION`
- `public/EXPLORADOR_OFFLINE_COMPLETO.html`
- `public/app.js`
- `public/index.html`
- `public/pdf-export.js`
- `tests/test_cardinalities_v2342.js`
- `tests/test_ci_sync_v23451.py`
- `tests/test_final_audit_v2345.js`
- `tests/test_hierarchy_complement_v2340.js`
- `tests/test_live_catalog_v23451.js`
- `tests/test_physical_projection_v2341.js`
- `tests/test_sanitation_v2338.js`
- `tests/test_tax_audit_v2343.js`
- `tests/test_version_lifecycle_v2344.js`

## Instalação
Aplicar ZIP incremental sobre o repositório da V2.3.45, preservando estrutura de pastas (inclusive `.github/workflows`). Preferir um único commit, com todos os arquivos, e conferir se o monitoramento não está executando simultaneamente. Não substituir `data/` nem `public/data/` por versões antigas. Em Actions, executar `Validar código e seleção` se necessário e observar resultado. Em Settings > Pages, GitHub Actions é recomendado para publicação preparada e verificação do comprovante; não é requisito para este hotfix.

## Limitações e próximas etapas
Não foi feito push remoto, execução hospedada do GitHub Actions, teste de navegador ou impressão física nesta correção. Os testes foram locais. Não há garantia de ausência de falhas novas causadas por futuras alterações do MOC. Em caso de atualização concorrente, o push automático falha de forma segura e a coleta deve ser repetida; o upload manual deve respeitar o estado mais recente. O diagnóstico XSD permanece em falha com 0 de 1.103 registros comparados: suporte a Chameleon Schema reservado à V2.3.45.2, seguido de saneamento fiscal e estabilização. Não se alterou nenhum relacionamento fiscal, pacote ou monitor de download. O checksum lista os bytes desta entrega, não de atualizações futuras do monitoramento.
