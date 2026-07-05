# Protocolo de Otimização e Conversão de Imagens — FlowNC

> **Versão:** v1.0 · 2026-07-05  
> **Área:** Marketing & Landing Page  
> **Status:** Ativo / Homologado  

---

## 1. Fluxo de Trabalho e Regra de Honestidade

Todas as mídias da landing page v2 do FlowNC devem cumprir rigorosamente as seguintes diretrizes para garantir conformidade técnica e comercial.

### Categorias de Imagens:
1. **Categoria A (Screenshots Reais):** Obtidos de capturas reais do software no Windows. **Nunca** altere essas telas ou insira simulações por IA.
2. **Categoria B (Atmosfera Industrial):** Fundos industriais ou criativos abstratos gerados por IA (Midjourney/DALL-E). Devem focar apenas em cavacos, spindles ou metalurgia fria, sem humanos ou telas de computador falsas.

---

## 2. A Ferramenta Automatizada: `tools/otimizar_imagens.py`

Desenvolvemos um script centralizado em Python para automatizar a conversão para WebP de alto rendimento, gerar a dupla escala (`@2x` retina e `@1x` padrão) e compactar os arquivos de acordo com o orçamento rígido de performance.

### O que o script faz:
1. **Preservação de Originais:** Copia a imagem original intacta para a pasta `site/v2/assets/img/original/` antes de qualquer edição.
2. **Dupla Escala:** Redimensiona a imagem para a largura retina correspondente (`@2x`) e cria a versão padrão (`@1x`) reduzida em 50%.
3. **Auditoria de Peso Interativa:** Comprime o arquivo a `q=80`. Se o tamanho exceder o limite (DoD), reduz a qualidade (passos de -5% até `q=45`). Se persistir acima do limite, reduz a escala física em passos de 5% (até 0.70) de forma iterativa até caber.

---

## 3. Instruções de Uso

### Pré-requisitos:
Certifique-se de que a biblioteca **Pillow** está instalada no ambiente virtual:
```bash
# Ativar venv e instalar Pillow se necessario
flownc/.venv/Scripts/pip install Pillow
```

### Opção A — Processamento Individual por Linha de Comando:
Você pode passar o caminho da imagem e especificar o tipo dela para que o orçamento correto de peso seja aplicado:
```bash
flownc/.venv/Scripts/python.exe tools/otimizar_imagens.py caminho/da/imagem.png --tipo [background|banda|fechamento|og-image|card|screenshot]
```

### Opção B — Processamento em Lote Automatizado:
1. Crie a pasta `site/v2/assets/img/bruto/`.
2. Jogue todas as novas imagens brutas lá.
3. Execute o script sem argumentos:
   ```bash
   flownc/.venv/Scripts/python.exe tools/otimizar_imagens.py
   ```
   *O script irá ler todas as imagens da pasta bruto, inferir a categoria pelo nome do arquivo (ex.: conter "hero" = background) e otimizar tudo automaticamente.*

---

## 4. Orçamento de Performance de Ativos (DoD)

| Tipo de Ativo | Largura Máxima (@2x / @1x) | Limite de Peso (@2x / @1x) | Formato Final |
| :--- | :--- | :--- | :--- |
| **background** (Fundo Hero / Seções) | 2560px / 1920px | $\le$ 250 KB / $\le$ 150 KB | WebP |
| **banda** (Transição de Seções) | 2560px / 1920px (Crop 21:9) | $\le$ 180 KB / $\le$ 100 KB | WebP |
| **fechamento** (CTA Inferior) | N/A / 1920px | N/A / $\le$ 120 KB | WebP |
| **og-image** (Metatags Sociais) | N/A / 1200px (1.91:1) | N/A / $\le$ 80 KB | WebP + JPEG Fallback |
| **card** (Bento Grid / Ilustrações) | 800px / 400px | $\le$ 120 KB / $\le$ 80 KB | WebP |
| **screenshot** (Prints de Tela Reais) | 1600px / 800px | $\le$ 200 KB / $\le$ 120 KB | WebP |
