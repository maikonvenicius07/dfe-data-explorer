# DF-e Data Explorer — V2.3.51-beta.1
Data: 02/12/2026. Base: DF-e_Data_Explorer_V2.3.50_COMPLETO.zip (VERSION 2.3.50-beta.1).

## Escopo e decisões
Revisão hierárquica e de cardinalidades a partir dos dados e do pacote XSD já arquivados. Nenhuma alteração fiscal automática. O motor original de comparação e a triagem V2.3.50 foram preservados. A nova análise identifica o pai físico (ignorando somente marcadores documentais explicitamente classificados), compara namespaces das declarações únicas e verifica o envelope de ocorrências por pai XML. Não multiplica pela ocorrência de elementos ancestrais: o filho de um item repetível é analisado por item, não por nota inteira. O envelope é calculado sobre as partículas enumeradas; não é validação de instância nem prova de vigência. Em escolhas com múltiplos ramos, o mínimo estrutural conservador é zero; declarações não únicas não recebem envelope. O mínimo condicional no JSON supõe escolha do ramo em todas as repetições e não é uma regra fiscal. Grupos/elementos CG/CE e escolhas permanecem em revisão, sem comparação normativa de ocorrência.

## Fonte e cobertura
Catálogo: NT 2026.008 v.1.01, 1.201 registros brutos, 1.168 consultáveis (65 marcadores documentais), 1.103 elegíveis. Pacote armazenado PL 010h v.1.03; SHA-256 bcbf6b277f79a6983d69016dfe0430f09b8a191997a4706a24938acddc18dc81. Esquema compilado localmente, 5 arquivos alcançáveis, 1.130 caminhos. Não foi realizada nova consulta externa nem certificação independente da vigência.

| Resultado hierárquico | Registros |
|---|---:|
| Raiz | 1 |
| Pai direto correspondente | 828 |
| Pai físico correspondente via marcador documental | 174 |
| Caminho pendente | 29 |
| Declaração pendente | 71 |
| Total | 1103 |

| Resultado de ocorrência | Registros |
|---|---:|
| Envelope numérico igual ao MOC | 774 |
| Ocorrência local igual, envelope diferente devido a partículas | 126 |
| Escolha a revisar | 97 |
| Diferença numérica (nem local nem envelope iguais) | 6 |
| Declaração pendente | 100 |
| Total | 1103 |

Essas duas tabelas são dimensões distintas dos mesmos 1.103 registros; não somar os totais. Correspondência de pai e igualdade numérica não equivalem a certificação fiscal. A classificação de 126 casos identifica um efeito estrutural, não elimina a necessidade de conferir a interpretação do MOC.

### Diferenças numéricas prioritárias
| ID | Campo / contexto | MOC | XSD local e envelope |
|---|---|---|---|
| N26a | ICMSST/pST | 1-1 | 0-1 |
| N26b | ICMSSN500/vICMSSubstituto | 1-1 | 0-1 |
| NA04 | ICMSUFDest/vBCFCPUFDest | 1-1 | 0-1 |
| UB43a | gIBSMun/gDevTrib/pDevTrib | 1-1 | 0-1 |
| UB62a | gCBS/gDevTrib/pDevTrib | 1-1 | 0-1 |
| ZF06 | guiaTransito/UFGuia | 0-1 | 1-1 |

O N26b em ICMSSN500 é distinto do N26b com vínculo pendente em ICMSST. A revisão contextual acrescenta esse caso aos cinco anteriormente classificados como divergência local direta. Não modificar o catálogo por semelhança de ID. Exemplo de contexto: B28/dhCont (local 1-1, envelope 0-1), com pai físico ide através de marcador documental; a diferença pode decorrer de sequência opcional. O sistema mantém a ocorrência documental original e exibe as duas leituras separadamente.

## Implementação
- scripts/nfe_xsd_context.py: cálculo e classificação, evidência de pai e namespace, detecção de ciclo/ausência em cadeia de marcadores, comparação numérica sem alterar registros.
- scripts/nfe_xsd_audit.py: contagem de alternativas dos compositores e geração do bloco contextReview no diagnóstico; campos legados preservados.
- public/app.js: painel independente recolhido em Central de Atualizações → Auditoria estrutural MOC × XSD → Revisão hierárquica e cardinalidades, filtros combinados, busca por campo/ID/chave/caminho, paginação e CSV. Mantida a triagem V2.3.50. Versão do guard de exportação e rodapé PDF corrigida durante regressão.
- public/data/auditoria_xsd_nfe.json: diagnóstico regenerado. Os demais 159 arquivos de data/ e public/data/ são idênticos ao ZIP-base.
- public/index.html, public/pdf-export.js, public/EXPLORADOR_OFFLINE_COMPLETO.html, VERSION, README.md, CHANGELOG.md: versão sincronizada e HTML offline regenerado.
- tests/test_context_review_v2351.py, tests/test_browser_context_v2351.py: novos testes. Workflows validar.yml e auditar_xsd_nfe.yml incluem os testes Python novos.
- ARQUIVOS_SHA256.txt e relatório técnico atualizados.

## Testes
102 testes Python do workflow (incluindo quatro novos), 14 suítes JavaScript, quatro verificações de sintaxe e dois scripts de auditoria JS: aprovados (após ajuste de versão, repetidos teste de guard, sintaxe app.js e testes de navegador). Chromium: revisão contextual e triagem anterior aprovadas, incluindo filtros, paginação, evidências e CSV. Regressão estrita de seleção e impressão: primeiro teste atingiu limite de execução; encontrado guard de versão do exportador desatualizado, corrigido e execução completa repetida com sucesso. PDFs reais de ICMS isolado (3 formatos e integrado), 335 registros autorizados, seleção entre 5 áreas, filtros e remoção; sem erros JS nos testes finais. Não executada toda a matriz de papel A3/A4 nem testes físicos nesta versão.

## Limitações e instalação
O diagnóstico permanece somente leitura, não certifica regras fiscais nem aplica correções nos 100 casos de declaração/caminho pendentes. Não cobre totalmente atributos herdados de simpleContent, escolhas ambíguas, wildcards e restrições complexas; os envelopes são estruturais e não devem ser usados para gerar regras fiscais automaticamente. O pacote armazenado é o alvo fixo do auditor atual. Não houve verificação externa de vigência ou publicação no GitHub. Atualização incremental sobre V2.3.50: preservar dados monitorados; se o catálogo tiver mudado, executar novamente a auditoria compatível e preparar publicação. Próxima fase V2.3.52: consolidação do monitoramento automático MOC/XSD e tratamento de diagnósticos desatualizados; a revisão fiscal documental continua pendente.
