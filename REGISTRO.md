# Registro do trabalho — Pipeline CI/CD

> Preencha cada etapa logo depois de executá-la. Use os **7 primeiros caracteres** do SHA de cada commit
> e cole os **links completos** das execuções da aba Actions. Trechos de log vão dentro de blocos de código.

## Identificação

- **Repositório:** https://github.com/engTSoares/pipeline-AV3-DevOps.git
- **Página publicada:** https://engtsoares.github.io/pipeline-AV3-DevOps/
- **Integrantes (nome completo — usuário do GitHub):**  
  1.[Tiago Da Encarnação Soares](https://github.com/engTSoares)
 

---

## Etapa 1 — Repositório criado

- **Commit:** `3a93591`
- **O que foi feito:** Criação do repositório com README vazio.

## Etapa 2 — Código Python

- **Commit(s):** `ff29fa5`
- **Arquivo(s) criado(s):** calculos.py
- **O que o programa faz (em 3 a 5 linhas):** Calcula o IMC de uma pessoa e o consumo diário de água. 
- **Funções principais e o que cada uma recebe e devolve:** calcular_imc (recebe peso e altura e retorna IMC arredondado em duas casas decimais) ; calcular_consumo_agua (recebe peso e retorna a quantidade de litros de água por dia arredondado em duas casas decimais) ; _validar_positivo (função de verificação do tipo de dado e condição)

| Função | Recebe | Devolve |
| --- | --- | --- |
| **calcular_imc** | peso e altura | IMC |
| **calcular_consumo_agua** |  peso | quantidade de litros de água por dia |



## Etapa 3 — Testes automatizados

- **Commit:** `
b81f09b
`
- **Arquivo:** `tests/test_calculos.py`
- **Testes criados:** `test_imc_peso_normal` , `test_imc_sobrepeso` , `test_agua_70kg` , `test_agua_80kg`, `test_imc_altura_zero` , `test_agua_peso_invalido`

| Teste | O que verifica | Valor esperado |
| --- | --- | --- |
| `test_imc_peso_normal` | IMC de 70 kg e 1,75 m | 22.86 |
| `test_imc_sobrepeso` | IMC de 90 kg e 1,80 m | 27.78 |
| `test_agua_70kg` | Consumo de água para 70 kg |  2.45 L|
| `test_agua_80kg` | Consumo de água para 80 kg | 2.8 L |
| `test_imc_altura_zero` | Altura zero é rejeitada | `ValueError` |
| `test_agua_peso_invalido` | Peso em texto ("abc") é rejeitado	 | `ValueError` |

## Etapa 4 — Workflow de integração contínua (CI)

- **Commit:** `0a9f151`
- **Link da execução:** https://github.com/engTSoares/pipeline-AV3-DevOps/actions/runs/46672971251/job/142732956813
- **Evento que disparou a execução:** o push do commit do arquivo ci-cd
- **Trecho do log com o resultado dos testes:**

```
Ran 6 tests in 0.001s

OK
```

- **Explique com suas palavras o papel de `on`, `jobs` e `steps` no seu workflow:**  
  +  `on:` define quando o workflow roda. No nosso caso, a cada push na branch main (e manualmente, por workflow_dispatch).  

  + `jobs:` define o que roda. Cada job é um conjunto de tarefas executado em uma máquina virtual própria. Aqui temos o job testes, em ubuntu-latest.  

  + `steps:` são os passos do job, executados em ordem. Baixam o código (checkout), instalam o Python (setup-python) e rodam os testes (run). Se um passo falhar, o job falha.

## Etapa 5 — Falha controlada e correção

- **Commit com o erro proposital:** ` 
f9e2077
` — **o que foi alterado:** alterei de 35 para 30 mL/kg na função `calcular_consumo_agua` .
- **Link da execução com falha:** https://github.com/engTSoares/pipeline-AV3-DevOps/actions/runs/46676506843/job/142745730381
- **Trecho do log com o teste reprovado:**

```
AssertionError: 2.1 != 2.45 within 2 places (0.3500000000000001 difference)

AssertionError: 2.4 != 2.8 within 2 places (0.3999999999999999 difference)
---------------------------------------
Ran 6 tests in 0.001s

FAILED (failures=2)
Error: Process completed with exit code 1.
```

- **Valor obtido:** 2.1 **Valor esperado:** 2.45
- **Por que o teste falhou:** O teste falhou porque era esperado 2,45 L para 70 kg (70 × 35 ÷ 1000). Com o fator alterado para 30, a função passou a devolver 2,1 L .
- **Commit de correção:** `5e49e06
`
- **Link da execução após a correção:** https://github.com/engTSoares/pipeline-AV3-DevOps/actions/runs/46678714505/job/142753742183

## Etapa 6 — Publicação no GitHub Pages

- **Commit que adicionou a publicação:** ` 
17da4d5
`
- **Link da execução:** https://github.com/engTSoares/pipeline-AV3-DevOps/actions/runs/46875046272
- **Endereço da página:** https://engtsoares.github.io/pipeline-AV3-DevOps/
- **Commit exibido na página:** `17da4d5` — é o mesmo da execução? Por quê?  
-> É o mesmo, pois o relatorio.py lê a variável GITHUB_SHA


- **Explique o caminho do commit até a página (onde os testes rodam, onde o Python roda, o que o Pages entrega):**  

`push` ocorre --> workflow é diparado  
--> job `testes` rodam --> sucesso testes ? --> job `publicar` roda e executa --> `relatorio.py` --> é gerado `site/index.html` --> empacotamento de `site/` e enviado --> GitHub Pages

## Etapa 7 — Bloqueio da publicação

- **Commit com teste falhando:** `a991b82
 `
- **Link da execução:** https://github.com/engTSoares/pipeline-AV3-DevOps/actions/runs/46877860554
- **Estado do job de testes:** Failure  
**Estado do job de publicação:** Skipped
- **Commit exibido na página antes da correção:** `17da4d5`
- **Qual linha do workflow impediu a publicação e por quê isso é importante:** `needs: testes`, isso é importante pois só vai para produção aquilo que é testado e aprovado. 
- **Commit de correção:** `312b26a
` — **link da execução:** https://github.com/engTSoares/pipeline-AV3-DevOps/actions/runs/46879745757 

- **Commit exibido na página depois da correção:** `312b26a`

## Etapa 8 — Documentação final

- **Commit final do README e deste registro:** `4d2e394
 `

## Dificuldades encontradas (opcional)

- Problema:  
  +  Durante a etapa 6, precisei alterar o arquivo .yml para fazer a publicação do site, entretanto estava apresentando erro ao realizar o push que viria ser o commit `17da4d5` . 
- Como resolvemos: Alterei a permissão do meu token de acesso para incluir `workflow`, assim consegui realizar o push do commit sem emprecilhos.
