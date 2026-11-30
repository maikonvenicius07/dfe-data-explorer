# DF-e Data Explorer — V2.3.30 / Hotfix de publicação 01

Data: 30/11/2026. Base: ZIP enviado pelo usuário `dfe-data-explorer-main (2)(1).zip`, commit 696d8f203bb3a12988d5ffda9d8e33b32010ff51. Mantida a versão funcional 2.3.30-beta.1; a correção afeta apenas publicação, diagnóstico e testes.

## Diagnóstico confirmado

- [Execução de publicação #36](https://github.com/maikonvenicius07/dfe-data-explorer/actions/runs/46455616609), job [Publicar site](https://github.com/maikonvenicius07/dfe-data-explorer/actions/runs/46455616609/job/141977805849). O log obtido registra `Reported success!` em 15:54:30 UTC. O comprovante foi baixado com SHA-256 correto. A última etapa `Confirmar versão e catálogos no endereço público` recebeu HTTP 404 em 8 de 8 tentativas; terminou com código 1 às 15:56:18 UTC.
- A listagem de Actions também apresenta `pages-build-deployment #64` aprovado e `Validar código e seleção #49` aprovado. A concorrência entre a publicação da branch e a personalizada é a hipótese principal para o comprovante ausente, não uma confirmação direta da configuração administrativa. O modo atual do Pages precisa ser conferido em Settings.
- O empacotamento local da versão enviada executou `prepare_release.py` e criou comprovante válido para 14 catálogos e 24 arquivos. A rede do ambiente local não permite acessar o host por curl. Não foi feita alteração remota.

## Correções

- `.github/workflows/publicar_paginas.yml`: consulta a configuração real de Pages (`gh api .../pages`, campo `build_type`). No modo workflow, gera e publica o pacote e verifica os 24 arquivos normalmente. No modo legacy, deixa o deploy por branch agir sozinho e registra alerta explícito de que a integridade não foi verificada. Modo desconhecido ou erro de API não é ignorado. O número de tentativas de confirmação passa de 8 a 12, com intervalo de 15 s, para tolerar propagação. Nenhuma falha de verificação no modo workflow é convertida em sucesso.
- `scripts/publication_receipt.py`: inclui HTTP status e caminho consultado na mensagem de falha, sem desativar a verificação dos hashes.
- `tests/test_pages_source_hotfix.py`: testa os três modos e a identificação do HTTP 404; usa comando gh simulado, não consulta rede.
- `.github/workflows/validar.yml`: inclui a nova suíte no CI.
- `CHANGELOG.md`, `ARQUIVOS_SHA256.txt` e este relatório: registro da correção e integridade do pacote.

## Testes e preservação

67 testes Python aprovados (63 anteriores e 4 novos), 4 suítes JS aprovadas; YAML interpretado com sucesso. Dados fiscais, históricos, código da interface, versão funcional e rotinas de importação/monitoramento preservados byte a byte. Não executado: novo deploy remoto, chamada real à API de configuração Pages pelo workflow corrigido, verificação pública dos hashes após a correção.

## Instalação (recomendado)

1. Abra https://github.com/maikonvenicius07/dfe-data-explorer/settings/pages . Em Build and deployment > Source, selecione GitHub Actions em vez de Deploy from a branch. Se já estiver em GitHub Actions, mantenha assim. A alteração é necessária para habilitar o comprovante público; o workflow não altera a configuração administrativa sozinho.
2. Extraia o ZIP incremental e substitua os arquivos nas pastas originais. Atenção: `.github` pode estar oculta. Não crie uma subpasta com o ZIP extraído dentro do repositório. Não use o pacote completo para sobrescrever catálogos que tenham sido atualizados após o commit de origem.
3. Faça commit na main. Em Actions, escolha Publicar Explorador no GitHub Pages. Confira se a execução referente ao novo commit já iniciou; se não, use Run workflow > main. Evite disparar execuções redundantes enquanto houver publicação em andamento.
4. O job de verificação de origem deve indicar GitHub Actions. O job Publicar site deve terminar com `Publicação confirmada` e 24 arquivos. Se ainda houver 404, confira o caminho indicado no log; não considere a integridade confirmada. O X da execução histórica #36 não é apagado pela nova execução.
5. Abra https://maikonvenicius07.github.io/dfe-data-explorer/public/ e pressione Ctrl+F5.

Se optar por manter a publicação via branch, o workflow personalizado fica dispensado com alerta; isso não comprova hashes nem publicação do artefato reconstruído. A solução preferida é GitHub Actions. O problema remoto só estará efetivamente encerrado após a nova execução confirmada.
