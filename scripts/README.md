# Scripts

Dois scripts para gerar a versão mobile e os PDFs. Rode os comandos da raiz do repositório.

## 1. Gerar o Markdown mobile

Converte as tabelas largas em cards verticais, melhores para ler no celular.

```bash
python3 scripts/build_mobile_cards.py tempo-execucao.md tempo-execucao-mobile.md
```

Se omitir o segundo arquivo, ele gera `tempo-execucao-mobile.md` ao lado da entrada. Usa só a biblioteca padrão do Python.

## 2. Gerar os PDFs

Converte os Markdown em PDF no formato 110 × 200 mm e salva em `pdf-cel/`.

```bash
uv run --offline --with weasyprint --with markdown python3 scripts/build_mobile_pdf.py tempo-execucao.md tempo-execucao-mobile.md
```

Saída: `pdf-cel/tempo-execucao.pdf` e `pdf-cel/tempo-execucao-mobile.pdf`.

Sempre passe os arquivos. Sem argumentos, o script mostra o uso e sai. Se o `--offline` falhar por falta de cache, remova a flag para o `uv` baixar os pacotes.
