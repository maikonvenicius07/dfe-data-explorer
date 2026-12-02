# DF-e Data Explorer — V2.3.50-beta.1
Data: 02/12/2026. Base: `dfe-data-explorer-main (6).zip`, VERSION 2.3.49-beta.1.

## Escopo e decisões
A próxima etapa planejada é auditoria das divergências MOC × XSD. Nesta entrega, a comparação existente (motor 2.3.45.2) foi reexecutada e complementada por uma triagem rastreável (versão 2.3.50). A triagem é somente leitura: nenhuma alteração automática de vínculos, cardinalidades, catálogos ou XSD. Não se considera uma coincidência de nome ou uma declaração reutilizada como certificação. Decisões fiscais dependem de revisão documental contextual e vigência; ficam para a próxima fase.

## Evidência e resultados
Catálogo recebido: 1.201 registros brutos; projeção ativa: 1.168 (65 marcadores documentais, 1.103 elegíveis). SHA-256 do catálogo: `9cf2590b39b8bd4e3030f3a161c31730600368130fde84f01613bc5eeb1566e6`.
Pacote arquivado pelo monitor: PL_010h_v1.03, NT 2026.008 v.1.01; SHA-256 `bcbf6b277f79a6983d69016dfe0430f09b8a191997a4706a24938acddc18dc81`. Compilação local bem-sucedida, cinco arquivos alcançáveis e 1.130 caminhos inventariados. Fonte e release são as registradas no monitor; não houve nova consulta externa ou certificação independente de vigência.

| Comparação | Quantidade |
|---|---:|
| Elegíveis examinados | 1103 |
| Correspondência única por caminho | 1003 |
| Ambíguos | 14 |
| Divergentes | 12 |
| Vínculos pendentes | 12 |
| Variantes com vigência pendente | 62 |
| Cardinalidade local igual | 755 |
| Cardinalidade local divergente | 5 |
| Cardinalidade contextual a revisar | 243 |

### Nova triagem
105 casos prioritários e 243 revisões contextuais (348 chaves distintas):

| Categoria | Casos |
|---|---:|
| Candidato com sinal contextual | 8 |
| Candidato único por nome | 9 |
| Múltiplos candidatos | 7 |
| Declaração reutilizada | 13 |
| Declarações distintas | 1 |
| Diferença local de cardinalidade | 5 |
| Vigência pendente | 62 |
| Revisão contextual da cardinalidade | 243 |

127 caminhos XSD sem correspondência única aceita pelo algoritmo: 84 com sinal contextual em algum registro MOC, 11 somente com coincidência de nome, 32 sem candidato MOC. Não são 127 campos ausentes confirmados. Os conjuntos são diagnósticos diferentes, não devem ser somados como número de erros fiscais.

### Casos relevantes
- N26b no ICMSST: três candidatos; o caminho documental e o pai correspondente favorecem o candidato ICMSST. Mantido pendente; as outras ocorrências do ID continuam independentes.
- IPI: O01 tem duas declarações distintas no mesmo caminho local; 13 registros derivados reutilizam a mesma declaração em contextos distintos. Não deduplicar nem escolher automaticamente uma alternativa.
- VA01–VA07: candidatos com sinais documentais; vigência e relacionamento continuam sujeitos à revisão.
- UB73–UB82: divergências entre caminho MOC e estruturas de crédito presumido XSD; candidatos por nome não autorizam mudança de pai.
- UB109, ZZ01: candidato único por nome, não certificação. UB90: variante de vigência pendente.
- YA03c/YA03d: caminhos candidatos sob detPag. Permanecem pendentes.
- W06d.1: `/NFe/infNFe/total/ICMSTot/qBCMonoRet` consta no inventário XSD; a coincidência com N43a em outro contexto não resolve o totalizador. Não acrescentado ao catálogo.
- Diferenças locais: N26a, NA04, UB43a, UB62a e ZF06. A cardinalidade efetiva e as escolhas serão revisadas na fase seguinte.

## Implementação
`nfe_xsd_review.py` gera categorias, candidatos, sinais contextuais, evidências de arquivo/linha, namespace, compositores e ocorrências locais; preserva chaves únicas e decisões pendentes. `nfe_xsd_audit.py` integra a triagem ao diagnóstico regenerado pelo mecanismo existente. O comparador original e seu identificador permanecem inalterados por compatibilidade. Painel em Central de Atualizações → Auditoria estrutural MOC × XSD → Triagem das divergências: escopo, categoria, busca, paginação de 20 resultados e exportação CSV filtrada; JSON completo inclui a triagem. Relatórios antigos continuam consultáveis, com aviso de que a triagem requer regeneração. A fila não é editor fiscal nem persiste decisões de aprovação. Versão de assets, cabeçalho, PDF e offline sincronizada.

## Testes executados
- 98 testes Python do workflow validar.yml: aprovados (inclui dois novos de triagem); 14 suítes JavaScript, quatro verificações de sintaxe e auditoria hierárquica: códigos de saída zero.
- Auditoria consolidada CLI: estado interno ok, diagnóstico corresponde ao hash do catálogo, sem certificação fiscal.
- Chromium, painel offline simulado: novo teste de triagem (filtro N26b, paginação, evidência ICMSST, CSV, caminho totalizador, cardinalidades contextuais), e regressão do painel anterior (JSON): aprovados, sem erros JS nesses testes.
- Regressão de impressão V2.3.49: A4 retrato e paisagem, 177 registros, aprovados; execução atingiu limite antes de concluir os casos A3, portanto não se declara aprovação integral dessa suíte nesta versão. Não executados todos os testes históricos de navegador, testes em aparelhos físicos, impressão física ou publicação remota.
- Comparação byte a byte com ZIP-base: 159 dos 160 arquivos em data/ e public/data/ idênticos; único arquivo alterado é o diagnóstico derivado `public/data/auditoria_xsd_nfe.json`. Catálogos, XSD, históricos, monitoramento e regras fiscais intactos. Nenhum arquivo original removido.

## Arquivos novos ou modificados
- scripts/nfe_xsd_review.py (novo), scripts/nfe_xsd_audit.py
- tests/test_divergence_review_v2350.py e tests/test_browser_divergence_v2350.py (novos)
- .github/workflows/validar.yml, .github/workflows/auditar_xsd_nfe.yml
- public/app.js, public/index.html, public/pdf-export.js, public/EXPLORADOR_OFFLINE_COMPLETO.html, public/data/auditoria_xsd_nfe.json
- VERSION, README.md, CHANGELOG.md, ARQUIVOS_SHA256.txt e este relatório.

## Instalação e limitações
Aplicar incremental sobre o ZIP V2.3.49 fornecido, mantendo os dados monitorados no repositório. Se o catálogo remoto mudou, o hash deve impedir o uso de diagnóstico incompatível: executar Auditar XSD NF-e e preparar publicação novamente. A triagem não certifica vigências, tipos, facetas, regras fiscais ou cardinalidades efetivas. O inventário mantém a limitação documentada de atributos herdados de simpleContent. O monitor apresenta erros de URL em outras publicações; tratamento previsto na fase de monitoramento. Não houve publicação no GitHub. Próxima etapa proposta V2.3.51: revisão contextual de hierarquia, cardinalidade e evidências antes de alterações fiscais autorizadas.
