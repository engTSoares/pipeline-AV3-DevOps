# Pipeline CI/CD: IMC e Consumo de Água

## O que o projeto faz
Programa em Python que calcula o IMC e o consumo diário de água a partir de peso e altura.
Um workflow do GitHub Actions executa testes automatizados a cada push na `main` e, se
todos passarem, gera e publica uma página no GitHub Pages mostrando os resultados e o
commit publicado.

## Como executar
```bash
python relatorio.py
```
Isso gera `site/index.html`. Abra o arquivo no navegador.

## Como rodar os testes
```bash
python -m unittest discover -s tests -v
```

## Página publicada
https://engtsoares.github.io/pipeline-AV3-DevOps/

## Pipeline
- Job `testes`: roda os testes com unittest.
- Job `publicar`: só roda se `testes` passar (`needs: testes`).

## Integrantes
1. Tiago Da Encarnação Soares — [engTSoares](https://github.com/engTSoares)
