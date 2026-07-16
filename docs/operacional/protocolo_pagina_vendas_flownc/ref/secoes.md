# ref/secoes.md — Biblioteca de Seções (FlowNC)

Formato por bloco: `objetivo · responde · elementos · regra de copy · erros · converte-porque`.
Usar a ordem de seções de `PROTOCOLO.md` FASE 3. Objeções vive fundida no FAQ (ticket baixo).

## Hero
- objetivo: em segundos, dizer o que é, para quem, qual valor.
- responde: "estou no lugar certo? é pra mim?"
- elementos: headline (H1 congelado) + subheadline + CTA primário (download-beta) + visual real
  do app (screenshot/vídeo do editor).
- copy: direta, orientada a resultado; vocabulário de oficina CNC (programa, G-code, offset).
- erros: jargão vago; muitos elementos acima da dobra; proposta genérica.
- converte-porque: relevância imediata reduz abandono.

## Headline
- objetivo: prometer benefício concreto em 3–5s.
- responde: "o que é? como me ajuda?"
- elementos: benefício/resultado palpável (ex.: trocar o mesmo código em N programas de uma vez);
  opcional público-alvo (quem programa CNC).
- copy: 5–12 palavras; verbo forte; específico > criativo.
- erros: foco em feature técnica; hipérbole sem prova; genérico ("líder de mercado").
- converte-porque: clareza vence teste dos poucos segundos.

## Subheadline
- objetivo: completar a promessa (como/por quê) e qualificar.
- responde: "sim, é pra mim."
- elementos: diferencial único (edição em lote com segurança); 1–2 frases.
- copy: contextual; sem repetir a headline.
- erros: redundância; detalhe secundário no topo; jargão.
- converte-porque: remove ambiguidade da promessa.

## CTA principal
- objetivo: transformar interesse na ação-alvo `download-beta`.
- responde: "o que acontece se eu clicar? vale?"
- elementos: verbo de ação + benefício/risco-zero (grátis, local, backup automático); botão destacado.
- copy: 1ª pessoa converte ("Quero baixar o beta grátis"); curto (máx ~5 palavras).
- erros: verbo genérico ("Enviar"); pedir dados demais (o gate pede só e-mail); baixo contraste.
- converte-porque: reduz risco percebido e explicita ganho.

## Benefícios
- objetivo: mostrar ganhos reais (resultado, não feature).
- responde: "por que me importar?"
- elementos: 3–6 itens; ícone + frase curta; sem número não medido.
- copy: 2ª pessoa; feature→benefício→resultado (ex.: "trocar T01 em 30 programas" → "sem abrir um
  por um" → "menos tempo de máquina parada").
- erros: listar features frias; parágrafos densos; % de ganho não medido.
- converte-porque: conecta oferta à dor do leitor.

## Demo / Animação do produto
- objetivo: prova visual substituta da prova social (não há depoimento/case hoje).
- responde: "como é usar? faz mesmo isso?"
- elementos: animação/vídeo espelhando o fluxo real do app (Conferir → Publicar); nunca inventar
  tela — plano de animação já existe em `docs/marketing/recurso_visuais/roteiro_videos/02-PLANO-ANIMACAO-DEMO.md` (33 passos).
- copy: legenda didática por etapa; sem hipérbole.
- erros: tela fictícia; recorte que engana sobre o que o app faz.
- converte-porque: transparência visual reduz incerteza quando não há prova social.

## Problema (dor)
- objetivo: ativar a dor antes da solução.
- responde: "isso me incomoda mesmo?"
- elementos: dor real e específica da persona — editar programa por programa, risco de erro
  manual, medo de corromper o arquivo.
- copy: empática; 2ª pessoa; sem tom derrotista (solução vem logo); sem quantificar tempo perdido
  sem medição.
- erros: dor genérica; dor que o produto não resolve.
- converte-porque: dor consciente aumenta motivação de mudança.

## Solução
- objetivo: mostrar como o FlowNC elimina a dor.
- responde: "resolve como? qual resultado final?"
- elementos: fluxo Conferir→Publicar; antes/depois (editar um a um vs. editar em lote); ícone/imagem real.
- copy: narrativa de uso ("você aponta a pasta, confere, publica"); foco na conquista.
- erros: voltar a falar de feature fria; deixar dúvida aberta (mandar ao FAQ).
- converte-porque: fecha o loop dor→alívio.

## Segurança do arquivo (backup automático)
- objetivo: neutralizar a objeção central da persona — "e se corromper meu programa?".
- responde: "é seguro mexer no meu arquivo?"
- elementos: explicar backup automático antes de publicar + etapa Conferir antes de aplicar;
  versão FlowNC da seção "Garantia" do protocolo genérico.
- copy: técnica e direta; sem prometer o que o app não garante.
- erros: prometer "zero risco" sem explicar o mecanismo; omitir o passo Conferir.
- converte-porque: garantia técnica verificável substitui prova social ausente.

## Como instalar + Guia SmartScreen
- objetivo: neutralizar a objeção nº 1 do download de .exe sem assinatura (SmartScreen).
- responde: "por que o Windows bloqueou? é seguro mesmo?"
- elementos: passo a passo visual de instalação; explicação de por que o aviso aparece (exe sem
  assinatura até o lançamento) e como prosseguir.
- copy: tom de transparência, nunca minimizar o alerta do Windows.
- erros: pular a explicação do porquê; instrução incompleta.
- converte-porque: instrução clara elimina o maior ponto de abandono no download.

## Aviso de Beta + expiração
- objetivo: honestidade como gatilho de confiança.
- responde: "vai ficar pago? o que acontece com meu beta?"
- elementos: data real de expiração (01/09/2026); o que acontece depois; sem escassez fabricada.
- copy: transparente, sem pressão artificial.
- erros: inventar contagem regressiva ou "vagas limitadas".
- converte-porque: honestidade sobre o modelo reduz desconfiança da persona.

## Prova social
- objetivo: reduzir risco — mas hoje o FlowNC **não tem nenhuma prova real** (pré-lançamento: sem
  logos, depoimentos, cases, números de uso). Estado padrão = **zero provas reais**, não exceção.
- responde: "outros usam? deu certo?"
- elementos: NÃO montar seção de logos/depoimentos/números — nem com placeholder. Redirecionar a
  função persuasiva para os substitutos legítimos: Demo/Animação (transparência visual), Segurança
  do arquivo (garantia técnica), Aviso de Beta (honestidade).
- copy: nenhuma alegação de uso/aprovação de terceiros.
- erros: qualquer prova fabricada, incluindo "número de downloads" não verificado ou avaliação
  genérica; placeholder "em breve depoimentos".
- converte-porque: os substitutos (transparência + garantia + honestidade) fazem o trabalho da
  prova social enquanto ela não existe. Ao coletar depoimento real de beta-tester (nome+cidade+
  máquina), reativar esta seção com prova real — nunca antes disso.

## ROI / Resultados — dormente
- sem dado real hoje — reativar quando existir prova coletada (medição real de tempo economizado).
- se necessário citar ganho antes disso: usar estrutura de cálculo/faixa rotulada como exemplo,
  nunca como número medido.

## Cases de sucesso — dormente
- sem dado real hoje — reativar quando existir prova coletada (beta-tester com depoimento nomeado).

## FAQ (com objeções fundidas)
- objetivo: dissolver dúvidas finais — ticket baixo funde as objeções aqui, sem seção separada.
- responde: as 6 objeções reais da persona (ver `ref/flownc.md`): SmartScreen, medo de corromper
  o programa, compatibilidade de dialeto/controle, necessidade de internet, futuro do preço após
  o beta, ".exe não abre".
- elementos: 5–8 perguntas curtas + respostas concisas, uma por objeção real.
- copy: educativa, tranquilizadora, sem jargão; reconhecer o receio → responder com fato/garantia.
- erros: evasivo ("consulte-nos"); não responder a uma das 6 objeções reais; "confie em nós" sem prova.
- converte-porque: reduz atrito de última hora e remove as barreiras que travam o "sim".

## CTA final + gate de e-mail
- objetivo: último chamado + captura do e-mail antes do download.
- responde: "por que agir agora? o que preciso preencher?"
- elementos: reforço do benefício principal + botão destacado + formulário de 1 campo (e-mail) +
  microcopy de privacidade/LGPD com link para `privacidade.html`.
- copy: diretiva; repetir a ação-alvo do hero; sem pressão artificial de urgência.
- erros: pedir mais de 1 campo; esconder a política de privacidade; link concorrente por perto.
- converte-porque: recaptura quem rolou até o fim com o menor atrito possível.

## Rodapé
- objetivo: credibilidade final + institucional mínimo.
- elementos: logo, contato, privacidade/termos.
- erros: links fora do escopo; scripts pesados; selo/certificação inexistente.
- converte-porque: fecha sinais de confiança sem distrair.
