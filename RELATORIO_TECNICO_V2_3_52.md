# DF-e Data Explorer — V2.3.52-beta.1

Data: 02/12/2026. Base: `dfe-data-explorer-main (5)(2).zip`, versão 2.3.51-beta.1, 503 arquivos. Escopo: consolidação do monitoramento e da sincronização, sem alterar regras fiscais, catálogos, relações hierárquicas ou seleções.

## Diagnóstico da base recebida

- MOC: rodada registrada em 02/12/2026, iniciada às 09:00:57 UTC (05:00:57 em Rondônia). Os 14 documentos registram `sem-alteracoes`. São registros históricos do ZIP, não novas consultas feitas nesta execução.
- XSD: rodada registrada às 09:01:25 UTC (05:01:25 em Rondônia); 10 famílias com status `parcial`, 309 publicações listadas somadas por família, 232 links diretos somados, 24 pacotes lidos nesta rodada e 60 referências armazenadas. Os totais por família não equivalem a itens únicos globais. O limite de quatro downloads por família/rodada e fontes sem links diretos restringem cobertura.
- Erros em URLs de download com espaços; não há evidência suficiente para substituir espaços por `+` ou reconstruir tokens. Links inválidos agora são descartados, mas as publicações continuam identificadas. O histórico recebido não foi reescrito.
- Falha em todos os índices de uma família podia manter contadores da rodada anterior. O novo monitor zera contadores da tentativa atual, preservando pacotes, publicações, eventos e datas anteriores de sucesso.
- A auditoria armazenada corresponde aos bytes do catálogo atual e do pacote compatível armazenado, bem como à rodada NF-e registrada. Isso não confirma vigência fiscal. 1.103 registros elegíveis examinados, 1.003 caminhos com correspondência única e 100 pendências; seis diferenças numéricas continuam sujeitas à revisão.

## Implementação

1. `scripts/monitor_health.py`: gera manifesto `public/data/saude_monitoramento.json`, determinístico e sem rede. Verifica identidade/contagem de 14 catálogos e 10 famílias. Associa hashes SHA-256 dos quatro arquivos de entrada (monitor MOC, monitor XSD, catálogo NF-e e diagnóstico), hash do pacote efetivamente disponível, procedência e rodada XSD. O pacote esperado usa a regra de compatibilidade já existente do auditor. Detecta ausência de diagnóstico, divergência de catálogo, rodada ou pacote. Não substitui catálogos nem reclassifica campos fiscais.
2. `public/app.js` e `public/index.html`: painel recolhível na Central de Atualizações; última tentativa e último sucesso separados, registros e pacotes, alerta de antiguidade de 48h pelo relógio local, aviso de erro e situação da auditoria. A interface web verifica hashes dos quatro arquivos de entrada antes de mostrar o diagnóstico detalhado; o carregamento assíncrono anterior não pode sobrescrever uma consulta posterior. A cópia offline informa que não consulta fontes oficiais e utiliza o manifesto gerado no pacote. O painel não substitui a verificação da publicação pública.
3. `scripts/monitor_xsd.py`: contadores da rodada reiniciados; validação de links sem espaços ou controles internos; preservação dos dados históricos, sem adivinhar URLs. Cobertura parcial continua sendo situação possível, inclusive em rodadas sem falhas de transporte.
4. `scripts/nfe_xsd_audit.py`: resolução do pacote a partir de raiz explicitamente informada para permitir testes isolados; regra fiscal e motor anteriores mantidos.
5. `scripts/prepare_release.py`, `scripts/build_offline.py`, `scripts/publication_receipt.py`: manifesto incluído na preparação, HTML offline e comprovante de publicação; hashes divergentes ou versão incoerente impedem confirmação do pacote. O manifesto não é assinatura criptográfica de terceiros.
6. Workflows: falhas fatais no monitor XSD não são mais ignoradas; cobertura parcial tem alerta e resumo, diagnóstico falho sinaliza a execução depois de publicar o estado seguro; manifesto integra commit e artefatos. Mantidos o agendamento diário às 07:17 de Rondônia, concorrência e push sem force/rebase. A coleta e publicação reais dependem da execução no GitHub. `COPIAR_PARA_WORKFLOW_GITHUB.txt` sincronizado.
7. Versão da interface e do PDF atualizada para 2.3.52. Nome do PDF passa a usar a versão da página, não número antigo fixo. Seleção estrita e motor gráfico preservados.

## Testes executados

- 110 testes Python dos 22 módulos definidos no workflow de validação: aprovados. Após ajustes finais, 34 testes direcionados de monitoramento, comprovante, sincronização e deployment foram repetidos e aprovados. As contagens não devem ser somadas, pois há sobreposição.
- 20 comandos Node do workflow, incluindo 14 suítes JavaScript, quatro verificações de sintaxe e dois auditores: aprovados. A checagem de sintaxe do app foi repetida após os últimos ajustes.
- Chromium: revisão contextual V2.3.51 (filtros, paginação, CSV); painel de saúde V2.3.52 (24 linhas, integridade, adulteração simulada, recuperação e offline); seleção estrita (PDFs reais, três formatos de diagrama, impressão de 335 registros, múltiplos campos, filtros e expansão). Todos os cenários executados passaram.
- O ambiente bloqueia navegação HTTPS de teste. No teste de saúde, transporte foi simulado com bytes reais dos arquivos; SHA-256 usa Web Crypto quando disponível, ou cálculo real Python por ligação de teste quando indisponível. Isso não é teste de comunicação com o GitHub Pages nem validação da infraestrutura em produção.
- Comparação byte a byte dos 160 arquivos originais em `data/` e `public/data/`: todos idênticos. Apenas um manifesto novo em `public/data/`. Nenhum dado fiscal ou histórico excluído.

## Limitações e critérios de aceitação pendentes

Não houve consulta nova às fontes externas, publicação no GitHub ou nova verificação de vigência dos XSD. O monitor anterior registrava cobertura parcial nas dez famílias; a versão melhora a transparência e segurança da sincronização, mas não garante acesso a todos os ZIPs oficiais. A regra do auditor continua específica para NT 2026.008 v.1.01 e pacote 010h v.1.03; referências posteriores requerem revisão de compatibilidade antes da comparação. A geração de relatórios em todos os tamanhos e orientações não foi reexecutada integralmente nesta versão. A rota opcional legada de atualização via servidor Render não foi consolidada; o fluxo principal é GitHub Actions. Não houve teste físico de celular ou impressora. A versão permanece beta.

## Atualização e verificação após instalação

1. Faça backup do repositório; aplique o ZIP incremental preservando os caminhos, inclusive `.github/workflows`. A base exata é o ZIP enviado na conversa. Não sobrescreva catálogos mais recentes com o ZIP completo.
2. Faça commit dos arquivos e execute `Validar código e seleção` e `Publicar Explorador no GitHub Pages`. Se o monitor publicar novos dados, deixe que o workflow gere novamente o manifesto e HTML offline com `python scripts/prepare_release.py`.
3. Execute `Importar leiautes de todos os DF-e` manualmente para testar a coleta real; verifique o resumo, os artefatos e o comprovante de publicação, inclusive status parcial. Compare a última tentativa com o último sucesso de cada família. Se necessário, execute `Auditar XSD NF-e` separadamente.
4. Abra Central de Atualizações → Saúde da sincronização MOC × XSD. Confirme que os hashes coincidem, que pendências permanecem identificadas e que a versão publicada é 2.3.52. Recarregue a página se houver cache de uma versão anterior.

Próximas etapas planejadas: V2.3.53 (desempenho, segurança e regressão), V2.4.0 (consolidação estável, condicionada à validação em produção e resolução/registro de pendências).
