# DF-e Data Explorer — V2.3.39-beta.1

Data: 01/12/2026. Base: V2.3.38 completa. Fase 1, etapa de validação dos XSD oficiais. **Implementação parcial da etapa: auditoria ampliada e testada; validação fiscal real bloqueada pela ausência do ZIP oficial.**

## Referência e limitação
- MOC: https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/Leiaute.html — NT 2026.008 v.1.01, publicada em 30/10/2026.
- Portal Nacional: https://www.nfe.fazenda.gov.br/portal/listaConteudo.aspx?tipoConteudo=BMPFMBoln3w%3D — pacote 010h v.1.03, publicado em 13/11/2026 (NT 2026.006 v1.00, NT 2026.008 v1.01, NT 2026.005 v1.00).
- A página nacional apresentou redirecionamento circular na consulta web; o ambiente local não resolve o host. O portal SVRS lista pacotes anteriores, não o 010h requerido. Não foi utilizado esquema alternativo como se fosse o oficial.
- Diagnóstico anterior do monitor (30/11): 28 publicações, 0 links diretos, 0 pacotes NF-e armazenados. Outros DF-e não foram alterados. Cinco vínculos de revisão permanecem abertos.

## Implementação
1. `scripts/monitor_xsd.py`: opener por execução com CookieJar e HTTPCookieProcessor para reusar cookies normais de sessão entre listagem e download, sem contornar CAPTCHA. Preserva HTTPS, lista autorizada, limite de bytes e checagem de redirecionamentos. O êxito no portal real ainda não foi demonstrado.
2. `scripts/nfe_xsd_audit.py`: inventário de todos os registros mesmo sem ZIP; cobertura explícita; candidatos com arquivo, linha, namespace e cardinalidade local quando disponíveis; manifesto SHA-256 dos arquivos efetivamente usados; variantes continuam pendentes de vigência, ainda que o caminho exista. Não modifica o catálogo. A compilação e a comparação de caminhos não certificam regras fiscais, identidade do release, tipos ou cardinalidades efetivas.
3. Central de Atualizações: resumo de cobertura e exportação CSV por campo (chave, ID, ordem, tag, pai, caminho, tipo documental, ocorrência, situação, cardinalidade, variante, candidatos e evidências). JSON mantém o diagnóstico detalhado. Sem novas ferramentas na tela principal.
4. Testes e workflows: novos testes unitários na validação e na ação independente. Versão dos assets e PDF sincronizada; HTML offline reconstruído.

## Diagnóstico real da base
| Indicador | Valor |
|---|---:|
| Registros brutos | 1201 |
| Registros projetados consultáveis | 1188 |
| Marcadores documentais/controle | 65 |
| Registros elegíveis para comparação | 1123 |
| Registros examinados contra o pacote real | 0 |
| Registros aguardando pacote | 1123 |
| Cobertura da comparação real | 0/1123 |
| Vínculos prioritários pendentes | 5 |

Não se trata de 1123 erros. Não há evidência suficiente para classificá-los contra o XSD oficial.

## Testes executados
- 86 testes Python, conjunto do workflow validar.yml, aprovados.
- Seis suítes JavaScript previstas no workflow, aprovadas; auditoria do motor hierárquico executada.
- Chromium em modo offline simulado: CSV com 1188 linhas de dados, JSON idêntico ao diagnóstico, seleção exclusiva de N01, MOC e prévia com uma linha autorizada, PDFs MOC/diagrama/ambos, sem NFe/infNFe como registros adicionais. Referências de caminho continuam permitidas, conforme V2.3.37.1. Zero erros JS no cenário testado.
- Testes de XSD usam esquemas controlados, não o pacote fiscal real. Teste de cookies utiliza opener simulado; não demonstra que o portal real responderá.
- Não realizados: publicação GitHub, impressão física, suíte histórica completa de navegador, validação com pacote oficial, teste de rede bem-sucedido.

## Próxima ação
Baixar o ZIP original 010h v.1.03 no Portal Nacional, sem extrair. Enviar na conversa ou colocar em `data/xsd_manual/nfe/010h_v1.03.zip` no GitHub. Executar a ação **Auditar XSD NF-e** ou localmente `python scripts/nfe_xsd_audit.py`. Código de saída 3 significa pacote ausente; 2 significa falha; 0 significa comparação executada, não certificação. Após execução conferir o manifesto e as evidências, revisar os cinco vínculos e só então iniciar a V2.3.40 conforme roteiro. A origem e versão de ZIP manual não são certificadas pelo nome do arquivo.

## Arquivos alterados

- `.github/workflows/auditar_xsd_nfe.yml`
- `.github/workflows/validar.yml`
- `ARQUIVOS_SHA256.txt`
- `CHANGELOG.md`
- `README.md`
- `RELATORIO_TECNICO_V2_3_39.md`
- `VERSION`
- `public/EXPLORADOR_OFFLINE_COMPLETO.html`
- `public/app.js`
- `public/data/auditoria_xsd_nfe.json`
- `public/index.html`
- `public/pdf-export.js`
- `scripts/monitor_xsd.py`
- `scripts/nfe_xsd_audit.py`
- `tests/test_browser_xsd_coverage_v2339.py`
- `tests/test_nfe_xsd_coverage_v2339.py`

Catálogos fiscais, históricos, pacotes XSD já coletados, motor hierárquico e seleção preservados. O incremental é relativo à V2.3.38 completa.
