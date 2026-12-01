# DF-e DATA EXPLORER — V2.3.45-beta.1
## Auditoria final documental NF-e/NFC-e — Fase 1
**Data:** 01/12/2026. **Base:** V2.3.44.1-beta.1. **Escopo:** consolidar o diagnóstico documental e testes da primeira fase; não certificar o leiaute fiscal nem substituir os XSD.

## 1. Resultado executivo
O catálogo original permanece com 1.201 linhas. A projeção anterior continua exatamente com 1.192 consultáveis e 10 históricas, considerando as recuperações e supressões documentais implementadas anteriormente. A auditoria classifica 1.202 registros (consultáveis + históricos), dos quais 65 consultáveis são marcadores documentais (64 sequências e uma regra de controle) e 1.127 são elegíveis a comparação estrutural. Os dez controles internos passaram. Isso demonstra a consistência dos mecanismos testados, não a conformidade com a legislação, nem validação integral de uma NF-e.

## 2. Diagnóstico consolidado
| Indicador | Resultado |
|---|---:|
| Linhas no arquivo original | 1201 |
| Registros consultáveis | 1192 |
| Registros históricos | 10 |
| Marcadores documentais | 65 |
| Elegíveis para confronto XSD | 1127 |
| Campos comparados com XSD oficial no relatório local | 0 |
| Raízes documentais NFe legítimas | 1 |
| Ramos sem pai confirmado / registros nesse ramo | 1 / 3 |
| Avisos de vínculo | 5 |
| IDs com mais de uma ocorrência consultável | 93 |
| Caminhos físicos candidatos repetidos | 1 |
| CG/CE | 100 |
| Registros no escopo tributário | 749 |
| Referências documentais de totalização localizadas | 41 de 42 |

O único caminho físico candidato repetido é `/NFe/infNFe/det/imposto/IBSCBS/gIBSCBSMono`, com chaves UB84|UB14k|1 e UB84|UB14k|2, variantes anterior e reformulada. Não deduplicar por caminho ou ID sem comprovar contexto, vigência e esquema. Os 93 IDs repetidos não equivalem a 93 erros. O relatório diferencia candidato físico e XPath indicativo; os cinco avisos e suas dependências não se tornam certificados por aparecerem na árvore. Os 8 apontamentos consolidados incluem a indicação do ramo UB109 além do seu aviso de vínculo (não são oito erros fiscais distintos).

## 3. Pendências de conferência
| Identificação | Situação e ação necessária |
|---|---|
| N26b vICMSSubstituto | Pai provisório; conferir no XSD |
| UB90 gIBSMonoAdValorem | Autorreferência documental tratada provisoriamente; conferir no XSD |
| UB109 gCredPresIBSZFM | Pai não resolvido; ramo de três registros |
| VA01 obsItem | Complemento de NT anterior; conferir vigência e caminho |
| ZZ01 Signature | Posição e namespace XMLDSig pendentes de esquema |
| UB84 | Variantes distintas e vigência não confirmada |
| W06d.1 qBCMonoRet | Ausente nos snapshots locais; presente no MOC online, ordem 331.04a, referência N43a; conferir extração e esquema antes de incorporar |
| XSD 010h v.1.03 | Relatório independente compatível com hash e referência do catálogo, status aguardando pacote; 0/1127 comparados |

Fontes consultadas em 01/12/2026: [Leiaute oficial](https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html), [Regras de validação](https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/RegrasDeValida%C3%A7%C3%A3o.html) (W06d.1-10), [Portal Nacional - Esquemas XML](https://www.nfe.fazenda.gov.br/portal/listaConteudo.aspx?tipoConteudo=BMPFMBoln3w%3D) (010h v.1.03 listado em 13/11/2026). Confirmada pontualmente a referência W06d.1, não realizada uma reextração integral do MOC online nesta entrega. O pacote oficial não está na base; não foi feita nova tentativa de download binário nesta etapa. Para completar as pendências V2.3.39/40, incluir o ZIP original em `data/xsd_manual/nfe/010h_v1.03.zip` e executar o auditor independente. Comparar caminhos, namespaces, compositores, restrições e vigências com evidências; não publicar correções automáticas sem revisão.

## 4. Implementação
- `finalNfeAudit`: relatório por registro a partir da mesma projeção consultável, incluindo chave, pai, classificação, caminho candidato, ocorrência, CG/CE, ciclo de vida, família tributária e alertas. Histórico separado, sem alterar seleção real. Dez verificações: chaves únicas, raiz NFe, pais estruturais, ciclos, histórico, marcadores sem XPath, sintaxe de atributos, ocorrências documentais, paridade do grafo/seleção, seleção isolada e expansão. O controle de pais verifica vínculos existentes declarados; ramos não resolvidos aparecem separadamente como pendências, não são tratados como válidos.
- Central de Atualizações: nova seção recolhível, tabela de verificações e pendências, pesquisa e filtros, exibição de até 100 registros e exportações integrais JSON/CSV (1.202 linhas de dados). O painel não certifica resultados do XSD; o diagnóstico independente mantém sua própria verificação. Sem novos controles na área principal.
- `scripts/audit_nfe_final.js`: comando local/CI com saída JSON e código de saída não zero se os controles internos falharem. Verifica associação do relatório XSD independente ao catálogo por SHA-256, referência e número de registros. Não é bloqueio de publicação fiscal; mesmo com relatório compatível o status fiscal fica não certificado. Evidência congelada desta entrega em `docs/auditoria_nfe_v2345.json`; executar novamente para novos snapshots. O workflow valida e exporta o resultado; não foi executado remotamente.
- Atualização de versão, cabeçalhos PDF e assets, HTML offline regenerado. Módulo XSD independente permanece na versão interna 2.3.44. Nenhuma alteração nas funções preexistentes do grafo/seleção, catálogos originais, monitoramento ou CSS do hotfix.

## 5. Testes executados localmente
| Teste | Resultado |
|---|---|
| Python, conjunto da workflow | 91/91 |
| JavaScript, todos os arquivos de teste JS | 13/13 |
| Auditoria interna consolidada | 10/10 |
| Injeção de defeitos (chave, pai, ciclo, ocorrência, marcador) | 5/5 detectados |
| UI Chromium: filtros, JSON/CSV, histórico, preservação da seleção e alternância DC-e | Aprovado |
| ICMS isolado, PDF mapa/leiaute/ambos e seleção dos 335 registros | Aprovado; sem pais desmarcados |
| Cinco áreas, filtros, expansão, atributos, remoção e ação coletiva | Aprovado |
| Tabela em 1440, 768, 390 px | 27/27 nomes horizontais em cada resolução |
| Tabela completa NF-e/NFC-e | 1192/1192 nomes horizontais |
| PDF A4/A3 retrato/paisagem, fonte 10/12 pt, margens 12/18 mm | Cinco combinações, 27/27 nomes em cada |
| Botão imprimir e baixar PDF | Bytes idênticos no cenário testado |
| Erros JS de página nos três testes de navegador | Nenhum |
| Dados fiscais e monitoramento | 70 arquivos byte a byte preservados |

A auditoria não comprova que todos os campos do MOC online foram capturados, não avalia semântica tributária de cada regra, não valida instâncias XML e não certifica cardinalidades XSD, vigências nem namespaces. Testes realizados no Chromium local; sem impressão física, sem publicação remota, sem execução de toda suíte histórica Python de navegador. O teste de nomes em PDF usou amostra de 27 registros e o cenário ICMS, não todos os campos em PDF. A Fase 1 está encerrada como etapa de implementação do roteiro, com pendências fiscais explícitas. Não usar os candidatos como mapeamento de produção sem conferência oficial.

## 6. Instalação e continuidade
Aplicar incremental sobre V2.3.44.1. Em outra base, usar ZIP completo. Ctrl+F5 após publicar. Próxima versão: V2.3.46 — motor gráfico do Diagrama XML, iniciando Fase 2. As pendências XSD das V2.3.39/40 e as revisões apontadas permanecem abertas e deverão ser retomadas quando o pacote for obtido. Preservar seleção livre CG/CE para documentação e impressão estrita.

## 7. Arquivos novos ou modificados
- `.github/workflows/validar.yml`
- `ARQUIVOS_SHA256.txt`
- `CHANGELOG.md`
- `README.md`
- `RELATORIO_TECNICO_V2_3_45.md`
- `VERSION`
- `docs/auditoria_nfe_v2345.json`
- `public/EXPLORADOR_OFFLINE_COMPLETO.html`
- `public/app.js`
- `public/diagram-state.js`
- `public/index.html`
- `public/pdf-export.js`
- `scripts/audit_nfe_final.js`
- `tests/test_browser_final_audit_v2345.py`
- `tests/test_final_audit_v2345.js`

Projeto completo: 391 arquivos. Incremental: 15 arquivos. Manifesto SHA-256 recalculado, excluindo seu próprio arquivo.
