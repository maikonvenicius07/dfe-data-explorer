# DF-e Data Explorer — V2.4.2
## Auditoria estrutural MDF-e — 04/12/2026

### 1. Base, escopo e decisões
Base: ZIP completo V2.4.1 entregue anteriormente (560 arquivos), que inclui o CT-e e a RC5 HOTFIX. O último ZIP do usuário (11) ainda era RC5; esta atualização incremental deve ser aplicada **sobre a V2.4.1**, não diretamente sobre RC5. Se necessário, instalar V2.4.1 primeiro. Não houve publicação remota. Escopo: leiaute geral do MDF-e e quatro modais, sem alterar dados brutos, seleção, impressão, monitoramento ou auditorias NF-e/CT-e. A versão do PDF foi atualizada sem mudança do renderizador.

### 2. Evidências e método
- MOC local: `public/data/mdfe/catalogo_atual.json`, 325 registros, extração 27/11/2026 13:10:27 UTC, SHA-256 de bytes `de580669381ca50b564b3c6b64292c94fa06df165c7d427dbddb49150205840d`; sourceHash `6397e36096f1e51591fa50c9163a33689af19707f0afed1f9fafac7b476cccd5`.
- Pacote armazenado pelo monitor: MDF-e 3.00b NT 2025.001 v1.03, publicado em 10/10/2025, 41 XSD, hash estrutural `ada44b547663203d4014b6ddfc69219551dfe05db822537193a5b038f7b4ecc5`, SHA-256 ZIP `952b5fe7979789495bfd8d93b934501420336b3142bbd0304f79dc395d0d87b0`.
- Fonte do pacote: https://www.cte.fazenda.gov.br/portal/listaConteudo.aspx?tipoConteudo=0xlG1bdBass%3D ; download registrado https://www.cte.fazenda.gov.br/portal/exibirArquivo.aspx?conteudo=KnJNEIBHgBg=
- MOC online: https://moc.sped.fazenda.pr.gov.br/MDFe/Leiaute.html ; regra F36b: https://moc.sped.fazenda.pr.gov.br/MDFe/RegrasDeValidacao.html . Portal SVRS https://dfe-portal.svrs.rs.gov.br/MDFE/Documentos lista schemas NT 2025.001 v1.04, indisponíveis na base examinada. Consulta às referências online nesta execução; sem reextração integral ou download da v1.04.
- Cinco entradas XSD compiladas com lxml, inventário por seção e namespace. Comparação por caminho contextual e pai confirmado, não apenas por nome de tag. Atributos usam @, assinatura namespace XMLDSig. Modais têm raízes autônomas, não se inventa caminho de incorporação pelo wildcard.

| Seção | MOC | Correspondências | Caminhos XSD |
|---|---:|---:|---:|
| Geral | 186 | 183 | 208 |
| Rodoviário | 91 | 89 | 89 |
| Aéreo | 7 | 7 | 7 |
| Ferroviário | 15 | 15 | 15 |
| Aquaviário | 26 | 26 | 26 |
| Total | 325 | 320 | 345 |

320 registros físicos com correspondência única por caminho (319 com grafia literal e um com grafia documental divergente explicitamente reconciliada); quatro marcadores documentais e um wildcard em infModal. 320/320 elegíveis à comparação por caminho, 24 CE e zero CG no catálogo examinado, todos os 24 CE com contexto choice encontrado. 320 ocorrências locais comparáveis, zero divergências locais; não certifica obrigatoriedade efetiva, facetas, vigência, regras fiscais ou documentos XML. 25 caminhos XSD sem representação direta no MOC, referentes à raiz MDFe e à estrutura interna de Signature (24). Não inventamos registros de MOC para estes caminhos.

### 3. Saneamento de vínculos com evidências
No MOC a sequência opcional de prestação parcial aparece sob `infCTe`; o importador deixa três registros sem pai resolvido. A projeção recupera apenas a sequência reconhecida, níveis 4,5,5,6, seção geral e caminho do dono comprovados. O XSD usa `infNFePrestParcial`, enquanto o MOC registra `infNFePresParcial` (Ele E, Tipo G). A regra F36b utiliza a grafia XSD; conservamos a grafia e classificação documentais, mostrando separadamente a grafia física. Não se trata de substituição genérica de nomes.

| Campo MOC | Pai físico | Caminho físico relativo a /MDFe/infMDFe/infDoc/infMunDescarga/infCTe | XSD linha |
|---|---|---|---:|
| indPrestacaoParcial | infCTe | /indPrestacaoParcial | 493 |
| infNFePresParcial | infCTe | /infNFePrestParcial | 504 |
| chNFe | infNFePrestParcial | /infNFePrestParcial/chNFe | 510 |

Arquivo `PL_MDFe_300b_NT012025_1.03/mdfeTiposBasico_v3.00.xsd`. Os três vínculos da origem são resolvidos na projeção; dados brutos inalterados. O teste com nível adulterado rejeita a recuperação. Namespace XPath `mdfe=http://www.portalfiscal.inf.br/mdfe`, `ds=http://www.w3.org/2000/09/xmldsig#`. Exemplo `/mdfe:MDFe/mdfe:infMDFe/mdfe:infDoc/mdfe:infMunDescarga/mdfe:infCTe/mdfe:infNFePrestParcial/mdfe:chNFe`.

### 4. Integração e prevenção de regressão
MDF-e → Central de Atualizações → Auditoria estrutural MOC × XSD do MDF-e. Consulta por campo, tabela, caminho, situação, vínculo, cardinalidade, choice e evidência arquivo/linha, download JSON, inclusive inventários e caminhos não representados. Inspector recebe XPath, nome físico e evidência. A comparação é gerada no processo de preparação do site e embutida no HTML online/offline. Guardas por documento, metadados e campos estruturais de cada registro rejeitam diagnóstico antigo; o MDF-e não tem technicalHash, portanto ausência equivalente a null é aceita, sem dispensar guardas. Gate verifica paridade online/offline e SHA de bytes do catálogo. Não existe alteração no monitoramento remoto; a referência XSD fixa exige revisão ao surgir um pacote novo. Diagnóstico pendente não modifica a projeção. O auditador também pode ser executado por `python scripts/mdfe_xsd_audit.py`.

### 5. Testes efetivamente realizados
- Comandos Python e JavaScript do job tests do workflow: 131 testes Python aprovados, 15 suítes JS anteriores aprovadas + nova suíte de projeção MDF-e aprovada (16). Dois scripts Node de auditoria existentes e verificações de sintaxe executados. Após o ajuste do guard, repetição dos 13 testes focados e do gate aprovada.
- Chromium: teste MDF-e real aprovado, três vínculos, grafia original e XPath físico, filtro, seleção estrita de três registros em relatório combinado e PDF, rejeição de catálogo alterado. Teste final adaptado para não fixar quantidade quando snapshot muda. A primeira tentativa expirou devido ao guard de metadados; tentativas de navegação local foram bloqueadas pela política do ambiente. A execução final com HTML embutido passou sem alteração dessa política.
- Regressões reais Chromium: CT-e com atributos de pagamento e PDF; visão recolhida ICMS (334 marcados, 24 visíveis, três referências, uma página); seleção estrita NF-e (335 autorizados, sem pais desmarcados, três formatos + integrado, cinco áreas, filtros e expansão). Quatro suítes Chromium executadas e aprovadas nesta etapa. Demais testes de navegador do workflow foram mantidos, não reexecutados integralmente. Teste CT-e passou a verificar a versão a partir de VERSION para não falhar a cada atualização.
- Preparação e gate: 14 catálogos e 10 famílias XSD. 190/191 arquivos sob data/ e public/data/ preservados byte a byte; apenas `public/data/saude_monitoramento.json` derivado foi regenerado. Nenhum XSD, catálogo ou snapshot original alterado. Não foi executada a validação no GitHub remoto nem impressão física.

### 6. Limites e continuidade
Comparação do pacote v1.03, não certificação fiscal vigente. A v1.04 precisa ser obtida e confrontada. Wildcard infModal e atributos herdados simpleContent não são integralmente certificados pelo inventário; eventos/serviços, instâncias e regras de negócio fora do escopo. A diferença de grafia não altera o campo apresentado no leiaute MOC. Próxima etapa planejada V2.4.3 — NF3-e (Energia Elétrica).

### 7. Instalação e arquivos
Aplicar ZIP incremental sobre V2.4.1. Se ainda estiver em RC5, aplicar primeiro V2.4.1, ou utilizar o completo após conferir se não há atualizações automáticas posteriores que precisam ser preservadas. Preservar caminhos e fazer um único commit; se houve monitoramento posterior, regenerar HTML e manifestos pelo `python scripts/prepare_release.py`. Conferir GitHub Actions e a interface. Lista de arquivos incrementais abaixo.

- `.github/workflows/validar.yml`
- `ARQUIVOS_SHA256.txt`
- `CHANGELOG.md`
- `README.md`
- `RELATORIO_TECNICO_V2_4_2.md`
- `VERSION`
- `public/EXPLORADOR_OFFLINE_COMPLETO.html`
- `public/app.js`
- `public/data/saude_monitoramento.json`
- `public/index.html`
- `public/pdf-export.js`
- `scripts/build_offline.py`
- `scripts/mdfe_xsd_audit.py`
- `scripts/release_gate.py`
- `tests/test_browser_cte_audit_v241.py`
- `tests/test_browser_mdfe_audit_v242.py`
- `tests/test_mdfe_audit_v242.py`
- `tests/test_mdfe_projection_v242.js`
