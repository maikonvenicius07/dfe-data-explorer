# DF-e Data Explorer — V2.3.44
## Controle de versões e vigências documentais — 01/12/2026

Base: ZIP completo V2.3.43. Versão de distribuição 2.3.44-beta.1. Sétima atualização trabalhada do roteiro oficial de 49 versões; V2.3.39 e V2.3.40 ainda parciais. Esta entrega implementa rastreabilidade, não um calendário fiscal certificado.

## 1. Implementação
- `scripts/nfe_version_history.py`: lê os snapshots JSON preservados, calcula SHA-256 do arquivo e registra separadamente os hashes da fonte e conteúdo técnico quando disponíveis, NT, data de publicação informada e data de captura. Compara pares consecutivos por identidade documental (ID, ordem, tag, pai); ignora mudanças isoladas de chave interna, combina primeiro conteúdo idêntico com multiplicidade, reconhece alteração de conteúdo somente se sobrar um par inequívoco. Ambiguidades são mantidas separadamente. Mudança de identidade não é inferida como transferência; registra presença/ausência no snapshot. Exporta as linhas originais antes/depois. Conservação das contagens verificada por asserção. Registra falhas de leitura. Não grava nos snapshots.
- `public/diagram-state.js`: `versionLifecycle` cria projeção independente para registros ativos e históricos, com estado principal, flags de contexto, NTs citadas (extração textual indicativa), observações, fonte, motivo e datas de vigência efetiva nulas. Estado principal segue prioridade histórico > variante > complemento > controle > vínculo > consultável; flags podem sobrepor-se. Não valida XSD nem calcula vigência. A coincidência de metadados com snapshot não é verificação criptográfica do catálogo em memória.
- Central de Atualizações > Versões, histórico e vigência documental (NF-e/NFC-e): painel recolhível de consulta, pesquisa, filtros, snapshots, pares consecutivos, resumo de diferenças, evidência W06d.1 e download JSON integral. Tabelas limitadas a 100 linhas visuais; detalhes antes/depois completos no JSON. Exibe erro de leitura quando aplicável. Oculto em outros DF-e. Sem alteração da seleção, navegação ou grafo.
- `build_offline.py` atualiza a carga JSON no index.html e no HTML offline; `prepare_release.py` chama o builder. A comparação reflete snapshots existentes no momento da construção, não todos os pacotes externos publicados. Não se alterou o monitor ou o importador; o auditor XSD mantém seu funcionamento, com versão do motor atualizada.

## 2. Resultados reais dos snapshots
| Captura (UTC) | NT | Registros brutos | W06d.1 |
|---|---|---:|---:|
| 25/11/2026 20:30:08 | NT 2026.008 v.1.01 | 1173 | 0 |
| 30/11/2026 18:15:48 | NT 2026.008 v.1.01 | 1201 | 0 |

SHA-256 dos arquivos: `546cb507ce1c1a7ed2b2e75fd320892f269f61f1fcd4b99981c9dd8cccce6dde` e `6925389325b8ed76b133d00ebfb0626b027c83f5782d3e384d1acaeee0ea8110`. Os dois arquivos têm a mesma referência NT e data de publicação informada (30/10/2026). Comparação: 1172 linhas idênticas, 29 presentes somente no snapshot posterior, 1 ocorrência ausente no posterior, nenhum par de conteúdo alterado ou ambíguo. Saldo +28. Entre as 29, grupos BB/BC (7) e registros da família N (22). A ocorrência Y01/cobr ausente é uma repetição; não é exclusão fiscal do grupo de cobrança. O histórico de extração e as melhorias anteriores de importação explicam por que não se deve interpretar essas diferenças como vigências ou novas exigências fiscais. Nenhum campo removido/inserido por este release.

## 3. Classificação documental atual
| Estado principal | Registros |
|---|---:|
| Consultável, não certificado | 1029 |
| Variante com vigência pendente | 88 |
| Complemento NT pendente | 7 |
| Controle documental | 63 |
| Vínculo pendente | 5 |
| Histórico documental | 10 |
| Total | 1202 |

São 1192 consultáveis + 10 históricos. Dois marcadores documentais recebem estado principal de variante, mas preservam a flag documental; total de controles/sequências 65. Estados principais não são contagens de todos os alertas herdados. Não foram determinadas datas efetivas de vigência de nenhum campo. Não há campo confirmado por XSD oficial nesta entrega. Registros originais, projeção, relações, 5 avisos hierárquicos e duas variantes preservados.

## 4. W06d.1 — evidência adicional e pendência
Consulta em 01/12/2026 ao [MOC Leiaute](https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html) e [Regras de validação](https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/RegrasDeValida%C3%A7%C3%A3o.html). O MOC apresenta 331.04a / W06d.1 / qBCMonoRet / E / W02 / N / 0-1 / 13v2; referência de totalização N43a. Regra W06d.1-10, modelos 55/65, indica aplicação em homologação a partir de 25/09/2023 e produção a partir de 30/10/2023. Datas da regra, não certificação de vigência do campo ou pacote. Ausente dos dois snapshots brutos. Teste HTML controlado comprova que a expressão de ordem do importador atual aceita 331.04a e extrai o registro. Não foi possível reproduzir a extração original com HTML bruto das duas datas; causa da ausência não comprovada. Por decisão conservadora, mantida pendência sem inserir o campo. XSD 010h v.1.03 permanece ausente.

## 5. Testes
- 91 testes Python do workflow aprovados, incluindo 4 novos: multiplicidade e chaves, ambiguidades, mudanças de pai, comparação real e aceitação da ordem W06d.1. 11 suítes JavaScript aprovadas, nova suíte verifica estados, ausência de datas efetivas e mutação de seleção, metadados e pendência. Sintaxe JS e auditoria estrutural sem ciclos.
- Chromium: painel, busca, filtro de 10 históricos, 30 eventos, exportação 1202 registros, retorno à impressão com uma seleção explícita, ocultação no DC-e, zero erros de página. O teste inicialmente usou rota oculta/registro não revelado e foi ajustado para navegar pelo documento ativo e verificar impressão de todos selecionados; não houve mudança funcional para forçar o teste.
- Regressão Chromium de seleção estrita: ICMS isolado, três formatos de diagrama e PDF integrado, 335 registros do cenário das imagens, múltiplos grupos, atributos, filtros, expansão, cinco áreas, remoção e seleção coletiva. Sem inclusão de pais desmarcados; zero erros JS.
- Empacotamento: comparação byte a byte com a base, nenhum arquivo excluído, catálogos brutos e snapshots preservados. Manifesto SHA-256 regenerado.

## 6. Limitações e continuidade
Não houve validação fiscal definitiva, download de pacote oficial, teste da vigência das variantes, reextração integral do MOC, publicação remota ou impressão física. Testes de navegador específicos; não toda a suíte histórica. O comparador é documental e por identidade conservadora, não associa mudanças de pai/ordem automaticamente. A próxima versão é V2.3.45 — auditoria final NF-e/NFC-e, com fechamento de pendências condicionado ao XSD oficial. Instalar incremental sobre V2.3.43.

## 7. Arquivos novos ou modificados

- `.github/workflows/validar.yml`
- `ARQUIVOS_SHA256.txt`
- `CHANGELOG.md`
- `README.md`
- `RELATORIO_TECNICO_V2_3_44.md`
- `VERSION`
- `public/EXPLORADOR_OFFLINE_COMPLETO.html`
- `public/app.js`
- `public/data/auditoria_xsd_nfe.json`
- `public/diagram-state.js`
- `public/index.html`
- `public/pdf-export.js`
- `scripts/build_offline.py`
- `scripts/nfe_version_history.py`
- `scripts/nfe_xsd_audit.py`
- `tests/test_browser_version_history_v2344.py`
- `tests/test_version_history_v2344.py`
- `tests/test_version_lifecycle_v2344.js`

Completo: 384 arquivos. Incremental: 18 arquivos.
