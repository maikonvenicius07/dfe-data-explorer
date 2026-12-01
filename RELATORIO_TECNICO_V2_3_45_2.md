# DF-e Data Explorer — V2.3.45.2-beta.1
## Correção do auditor XSD — 01/12/2026

### Base e escopo
Base: ZIP completo V2.3.45.1 aprovado pelo usuário. Corrigir a falha `Include sem namespace equivalente (chameleon não suportado)`; não editar o catálogo MOC nem aplicar automaticamente correções fiscais. A V2.3.46 continua reservada ao planejamento oficial.

### Implementação
- O carregador resolve `xs:include` sem `targetNamespace` adotando o namespace efetivo do inclusor. Cada contexto é identificado pela dupla arquivo/namespace; inclusões aninhadas e reutilização em namespaces diferentes são suportadas. `xs:import` mantém seu próprio namespace; incompatibilidades, dependências ausentes/externas e redefine/override continuam rejeitados. Limite de 256 contextos.
- A compilação lxml utiliza os bytes originais e resolução local restrita ao ZIP. O inventário registra namespace efetivo, caminho, arquivo e linha da declaração, ocorrência local, compositores e evidência do tipo nomeado (inclusive arquivo e linha do tipo compartilhado quando encontrado). Não se modifica o XSD.
- O manifesto distingue namespace declarado e efetivo e indica inclusão chameleon. O relatório é associado ao SHA-256 do catálogo e à referência documental; painel online/offline e CLI consolidada reconhecem o motor 2.3.45.2.
- O diagnóstico de referência é entregue em `public/data/auditoria_xsd_nfe.json`. Se o monitor já tiver atualizado o catálogo em main, o hash protege contra uso do diagnóstico antigo online; execute o workflow Auditar XSD NF-e para regenerar com o catálogo do repositório. HTML online/offline deve ser preparado com `python scripts/prepare_release.py`. O monitor também já executa o auditor durante a atualização automática.

### Evidência real
Pacote armazenado pelo monitor no ZIP-base: PL_010h_v1.03; publicação registrada pelo monitor em 13/11/2026, NT 2026.006 v.1.00, 2026.008 v.1.01 e 2026.005 v.1.00.
Fonte registrada: https://www.nfe.fazenda.gov.br/portal/exibirArquivo.aspx?conteudo=YhWikFoTxUo=
SHA-256 dos bytes ZIP: `bcbf6b277f79a6983d69016dfe0430f09b8a191997a4706a24938acddc18dc81` (o identificador do monitor é hash estrutural, não o hash binário).
Entrada `PL_010h_v1.03/NFe/nfe_v4.00.xsd`. Dos nove XSD do ZIP, cinco são alcançáveis pela entrada NF-e, incluindo `DFeTiposBasicos_v1.00.xsd` (namespace declarado vazio; efetivo `http://www.portalfiscal.inf.br/nfe`) e o namespace XMLDSig. Os quatro arquivos de eventos estão fora deste escopo. Compilação lxml bem-sucedida. Procedência registrada pelo monitor, sem certificação independente da release pelo conteúdo.

| Indicador | Resultado |
|---|---:|
| Registros consultáveis | 1.168 |
| Marcadores documentais | 65 |
| Registros elegíveis examinados | 1.103 |
| Caminho correspondente único (nomes locais) | 1.003 |
| Caminho ambíguo | 14 |
| Caminho divergente | 12 |
| Vínculo MOC pendente | 12 |
| Variante com vigência pendente | 62 |
| Caminhos XSD inventariados | 1.130 |
| Caminhos sem correspondência MOC única aceita pelo algoritmo | 127 |

Cobertura de comparação 100%; correspondência única 90,93% dos elegíveis. Os 127 caminhos incluem alternativas pendentes e estruturas não documentadas, não 127 erros confirmados. Entre 1.003 correspondências: 755 cardinalidades locais iguais, 243 exigem revisão contextual, cinco diferenças locais (N26a pST, NA04 vBCFCPUFDest, UB43a e UB62a pDevTrib, ZF06 UFGuia). Não equivalem automaticamente a erros fiscais. O inventário sinaliza limitação na herança de atributos de simpleContent.

### Evidências para a próxima versão
- N26b: três candidatos contextuais (ICMS60, ICMSST, ICMSSN500); não selecionar pelo nome.
- UB90: candidato `/NFe/infNFe/det/imposto/IBSCBS/gIBSCBSMono/gIBSMonoAdValorem`.
- UB109: candidato `/NFe/infNFe/det/imposto/IBSCBS/gCredPresIBSZFM`.
- VA01: `/NFe/infNFe/det/obsItem`.
- ZZ01: `/NFe/Signature`, namespace `http://www.w3.org/2000/09/xmldsig#`.
- W06d.1: `/NFe/infNFe/total/ICMSTot/qBCMonoRet` existe no XSD; não foi adicionado ao catálogo.

### Testes executados
- 96 testes Python (conjunto do workflow validar.yml) aprovados; inclui 3 novos testes: inclusão aninhada em namespaces distintos, rejeição de namespace incompatível, pacote real monitorado. Tentativa de executar indiscriminadamente todos os testes históricos Python não concluiu; não é alegada aprovação dessa suíte global.
- 14 suítes JavaScript executadas e aprovadas. Testes históricos e catálogo corrente preservados.
- `node --check public/app.js` aprovado; `prepare_release.py` concluído; auditoria consolidada 10/10 verificações internas e relatório XSD compatível com o catálogo, sem certificação fiscal.
- Teste de navegador Chromium offline simulado: painel, CSV e JSON, seleção individual ICMS, MOC e prévia com uma linha, PDFs MOC/diagrama/ambos sem pais desmarcados, zero erros JS. Não executados todos os testes históricos de navegador, impressão física ou publicação remota.

### Arquivos alterados
- `scripts/nfe_xsd_audit.py`, `scripts/audit_nfe_final.js`.
- `tests/test_chameleon_v23452.py` (novo), `tests/test_browser_xsd_coverage_v2339.py`, `tests/test_browser_xsd_review_v2335.py` (suportam relatório executado além de espera).
- `.github/workflows/validar.yml`, `.github/workflows/auditar_xsd_nfe.yml`: testes novos.
- `public/app.js`, `public/index.html`, `public/pdf-export.js`, `public/EXPLORADOR_OFFLINE_COMPLETO.html`, `public/data/auditoria_xsd_nfe.json`.
- `VERSION`, `README.md`, `CHANGELOG.md`, manifesto SHA-256 e este relatório.

### Instalação e limites
Incremental sobre V2.3.45.1; preserve todas as pastas de dados existentes, especialmente `data/xsd_monitor`. Apenas o diagnóstico gerado muda em public/data. Se o catálogo remoto avançou, a auditoria precisa ser regenerada. Faça um único commit e confira Validar código e seleção e Auditar XSD NF-e (execução manual se necessário). Nenhum relacionamento ou catálogo fiscal foi alterado. Comparação por caminho não certifica namespaces MOC, vigências, regras de negócio, facetas, tipos ou cardinalidades efetivas. A próxima versão V2.3.45.3 deve tratar as divergências com evidências reais, incluindo W06d.1; V2.3.45.4 estabilizará monitoramento e publicação.
