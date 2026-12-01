# DF-e Data Explorer — V2.3.42-beta.1

## Escopo e base
Fase 1 — Cardinalidades e alternativas CG/CE. Base: ZIP completo V2.3.41 entregue anteriormente. Mantém os catálogos, chaves estáveis, grafo documental, projeção física indicativa, navegação, seleção e impressão estrita. O MOC (https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/VisaoGeral.html, seção 4.2.7) define CG e CE como grupos e elementos exclusivos e descreve a coluna Ocor. O leiaute (https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html) consultado indica NT 2026.008 v.1.01. Não foi disponibilizado o pacote oficial compatível 010h v.1.03 na base. Não houve certificação fiscal nem alteração das cardinalidades originais.

## Implementação
- `parseOccurrence` interpreta limites locais documentais, inclusive espaços, hífen e notações `n`/`unbounded` (representação aberta, não confirmação do limite XSD). Rejeita intervalos invertidos, valores não reconhecidos e números fora do intervalo inteiro seguro. O texto original da ocorrência permanece intacto.
- `cardinalityProjection` cria consulta independente indexada pela chave estável. Distingue CG/CE, condições de alternativa própria ou ancestral, ancestrais opcionais, ancestrais repetitivos e sequências documentais. As categorias de interpretação são prioritárias (não mutuamente exclusivas enquanto condições); os vetores preservam as condições concomitantes. Nenhum mínimo local é tratado como obrigatoriedade global, e nenhum máximo local é multiplicado para inferir limite efetivo. Ramos pendentes e variantes mantêm a situação da projeção anterior.
- Candidatos CG/CE de mesmo pai documental são apenas pistas para revisão: não são famílias exclusivas confirmadas. Exemplo crítico: ICMS, IPI, II e ISSQN aparecem com classificação CG no mesmo pai documental; não se presume que constituam uma única escolha. Sequências `-x-` permanecem marcadores, nunca tags artificiais. A projeção não altera a seleção.
- Consulta Diagrama XML > Opções avançadas > Cardinalidades e alternativas CG/CE (MOC), com pesquisa, filtros por categoria/ocorrência/interpretação, até 100 linhas por consulta e JSON completo. Específica para NF-e/NFC-e. Ficha técnica mostra interpretação local; diagrama e impressão do diagrama mostram siglas CG/CE compactas, sem criar novas caixas. MOC conserva sua coluna Ele e os limites originais. Legenda esclarece que famílias e limites XSD estão pendentes.
- Auditor XSD passa a registrar os compositores `sequence`, `choice`, `all` e referências de grupos percorridos por cada declaração: arquivo, linha, caminho da declaração, índice de ramo e limites locais. Preserva a evidência do contexto em que o compositor foi encontrado, distingue escolhas independentes e alternativas que são sequências de vários elementos. Não compara CG/CE como simples obrigatoriedade local. A evidência fica no diagnóstico XSD quando um pacote compilável for fornecido; ainda não é uma certificação de restrições efetivas, namespace, vigência ou regras fiscais. Não calcula a cardinalidade efetiva global; não restringe a seleção documental.
- Atualiza versão e assets, recompila HTML offline, acrescenta testes automatizados ao workflow. Sem novas dependências.

## Indicadores do catálogo projetado local
| Indicador | Total |
|---|---:|
| Registros consultáveis | 1192 |
| CG | 67 |
| CE | 33 |
| Total CG/CE | 100 |
| Interpretação condicional à alternativa própria ou ancestral | 714 |
| Interpretação condicional a ancestral opcional, sem classificação anterior | 300 |
| Opcional local, sem classificação anterior | 96 |
| Obrigatório local, sem classificação anterior | 81 |
| Controle documental | 1 |
| Limite local repetitivo | 24 |
| Registros confrontados com pacote XSD oficial | 0 |

As 5 categorias de interpretação (714+300+96+81+1) constituem uma partição; o número de registros repetitivos e CG/CE é transversal. Não são contagens de erros ou de conformidade. Sequências e variantes integram a projeção documental. O resultado permanece 0/1127 registros elegíveis confrontados com o XSD real.

## Testes executados
- 87 testes Python definidos no workflow, 9 suítes JS e auditoria do grafo aprovados. Nova suíte testa ocorrência, CG/CE, ancestrais e seleção livre. Novo teste Python usa XSD controlado com duas escolhas independentes, uma opcional e outra repetitiva, inclusive ramo com sequência de dois campos: confirma identidades e limites distintos. Nenhum XSD simulado é tratado como fonte fiscal oficial.
- Chromium offline: consulta 67 CG e 33 CE, pesquisa, download JSON de 1192 registros, seleção simultânea e independente de CNPJ, CPF, ICMS00, ICMS20; MOC e prévia contêm exclusivamente as quatro chaves, geração real dos PDFs MOC/diagrama/ambos, troca para DC-e, zero erros JS.
- Regressão Chromium de seleção estrita: ICMS isolado, seleção de 335 registros, atributos, grupos recolhidos, filtros, remoção, cinco áreas, seleção coletiva, limpeza, mapas e PDFs; aprovado. Nenhum ancestral desmarcado inserido como registro adicional.
- Conferência de pacotes: comparação byte a byte com a base; incremental inclui somente novos/modificados; sem exclusão de arquivos. Catálogos fiscais brutos inalterados; diagnóstico de auditoria regenerado.

## Limitações e decisões
A distinção de alternativas é documental, não um validador de XML de instância. O mesmo pai pode conter escolhas distintas, e uma escolha pode admitir grupos compostos, ausência ou repetição. Os limites reais, famílias de escolha, cinco avisos estruturais e vigência de variantes dependem do XSD oficial. A versão 2.3.39 e a 2.3.40 permanecem parcialmente concluídas. A auditoria documental foi aplicada inicialmente à NF-e/NFC-e; outros DF-e foram preservados. Não foram realizadas publicação remota, impressão física ou toda a suíte histórica de navegador. O navegador foi testado offline. Não se alterou o leiaute principal nem se criou nó fictício `choice`.

## Próxima versão
V2.3.43 — Auditoria dos grupos tributários (ICMS, IPI, PIS, COFINS, ISSQN, IBS, CBS, IS e totalizadores). Preservar seleção livre para documentação; confrontar fontes oficiais antes de afirmar conformidade. A obtenção do pacote XSD oficial continua prioritária.

## Arquivos novos ou alterados
- `.github/workflows/validar.yml`
- `ARQUIVOS_SHA256.txt`
- `CHANGELOG.md`
- `README.md`
- `RELATORIO_TECNICO_V2_3_42.md`
- `VERSION`
- `public/EXPLORADOR_OFFLINE_COMPLETO.html`
- `public/app.js`
- `public/data/auditoria_xsd_nfe.json`
- `public/diagram-state.js`
- `public/index.html`
- `public/pdf-export.js`
- `scripts/nfe_xsd_audit.py`
- `tests/test_browser_cardinalities_v2342.py`
- `tests/test_cardinalities_v2342.js`
- `tests/test_xsd_choices_v2342.py`

Completo: 376 arquivos; incremental: 16 arquivos.
