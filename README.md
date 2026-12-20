<div align="center">

# russodev-anime

**Português (Brasil)** | [English summary](#english-summary)

![VERA e NINA no choque do ato 3](docs/images/hero-clash.gif)

</div>

> Uma skill para fazer um curta de luta em anime com IA na [Higgsfield](https://go.rotasaas.com/anime-gh): elenco original, ficha de personagem e de cenário, blockout de câmera, rascunhos em 480p, falas em japonês, edição com takes inteiros e versão vertical para Reels. É o método por trás de VERA vs NINA, 19,7 s feitos em cerca de duas horas com o Kling 4.5 Preview. As fichas dos personagens e dos cenários saíram do [Anime Studio](https://higgsfield.ai/anime-studio?utm_id=vxaumh&utm_source=github&utm_medium=influencer&utm_campaign=029_anime_kling45&utm_content=russodev_029_anime_studio) da Higgsfield, e recomendamos começar por ele. Ele roda sobre o próprio Kling 4.5 com camadas por cima. No teste do Russo, três delas limparam os artefatos dos rascunhos de 480p: o prompt que o próprio Studio escreve, os desenhos por segundo (fps 8, 12, 16 ou 24) e o redesenho no estilo de um primeiro quadro que não é anime. Estilo e paleta não estavam entre elas.

O resultado: [o Reel no Instagram](https://www.instagram.com/p/DhJbTe3BsG2/). A skill cobre o processo inteiro desse filme, sem pular passo: conceito e plano, teste de estilo, fichas, referências de câmera com mais de 3 pontos de fuga, blockout, cinco rodadas de rascunhos, finais em 1080p, edição com J cut, L cut e fade de áudio, versão 9:16, legenda em japonês e português e a legenda do post, com os números reais de cada etapa.

## Instalar

Entregue o link para o seu agente:

```text
Instale esta skill para mim: https://github.com/jonrusso/russodev-anime
```

O agente segue o [INSTALL_FOR_AGENTS.md](INSTALL_FOR_AGENTS.md). Ou instale você mesmo:

```bash
npx skills add jonrusso/russodev-anime
```

```text
/plugin marketplace add jonrusso/russodev-anime         # Claude Code
/plugin install russodev-anime@russodev-anime
```

Manual: copie `skills/russodev-anime` para `~/.claude/skills/` (Claude Code) ou `~/.agents/skills/` (ChatGPT).

Depois conecte a sua conta da Higgsfield: no Claude ou no ChatGPT, adicione o conector `https://mcp.higgsfield.ai/mcp` e faça login. Ou use a CLI `higgsfield` com `higgsfield auth login`. E diga:

> Use a skill russodev-anime. Me entreviste sobre a minha ideia de luta, monte o elenco, as fichas e o blockout, e me pergunte antes de gastar créditos.

A skill e os guias estão em inglês de propósito: é a língua em que os agentes e os modelos de vídeo trabalham melhor. Pode conversar com o agente em português normalmente.

## Duas rotas

| | Rota A: Kling 4.5 References | Rota B: Anime Studio |
|---|---|---|
| O que é | o que fizemos em VERA vs NINA | o framework oficial da Higgsfield |
| Vídeo | um ato por chamada, 6 a 7 s | uma cena de 3 a 45 s com planos numerados |
| Referências | fichas, quadros do blockout e dos rascunhos | até 10 imagens ou uma folha de referência como primeiro quadro |
| Por baixo | Kling 4.5 direto | Kling 4.5 com o estúdio por cima: prompt escrito pelo Anime Studio, desenhos por segundo, redesenho do 1º quadro, estilo e folha de referência |
| Artefatos do 480p | à mão, pelo prompt e pela conferência | no teste do Russo, limpos pelo prompt do Studio, pelos desenhos por segundo e pelo redesenho do 1º quadro |
| Situação | testada, com filme pronto | documentada pela Higgsfield; um teste do Russo nos artefatos, sem filme pronto |

As duas usam as mesmas fichas do Anime Studio, o mesmo brief e as mesmas regras de fala e de espaço. A skill também ensina a usar o conector MCP, a CLI da Higgsfield (com preços conferidos por `generate cost`) e as [skills oficiais da Higgsfield](https://github.com/higgsfield-ai/skills).

## Como funciona

```
conceito ─▶ teste de estilo ─▶ fichas ─▶ refs de câmera e blockout ─▶ rascunhos 480p ─▶ edição ─▶ 1080p ─▶ Reels
 grátis       3,5 créditos     1,75 cada   grátis     1 crédito/s        grátis   só o que entrou   grátis
```

| | |
|---|---|
| ![Teste de estilo](docs/images/style-test-crisp-pop-vs-modern-tv.jpg) | ![Fichas](docs/images/sheets-nina-and-locations.jpg) |
| **Teste de estilo:** a mesma ficha em dois estilos, escolha no olho | **Fichas travadas:** personagens e cenários que todo take vê |
| ![Blockout](docs/images/blockout-camera-frames.jpg) | ![Cinco rascunhos](docs/images/act1-five-drafts.jpg) |
| **Blockout em Three.js:** a câmera nunca para e a velocidade casa em cada corte | **Rascunhos em lote:** cinco por ato, lado a lado |

O que os scripts conferem antes de qualquer gasto (`check_prompt.py`): tags de imagem em ordem, faixas de tempo cobrindo a duração, fala só em japonês, "no subtitles" no prompt, nenhum nome de anime, jogo ou estúdio, aviso de dolly zoom e de flash em todo golpe, e o tamanho do prompt. Depois: `same_take.py` prova que o 1080p é o mesmo take do rascunho, e `compare_sequences.py` prova que a troca de mídia não mexeu na edição.

O caso completo, com custos e todos os erros: [examples/vera-nina/CASE_STUDY.md](examples/vera-nina/CASE_STUDY.md).

## O que custou de verdade

O plano foi cotado em 113,5 créditos e o filme custou 533,5 em 19/12/2026: 5 fichas, 37 rascunhos, 9 finais em 1080p e um reframe para 9:16. 77,5 eram evitáveis (1080p feito antes da edição). O reframe de 99,75 era o caminho certo para o vertical, mas foi descartado antes de o Russo ver. Um primeiro filme com uma rodada de cinco rascunhos por ato fica perto de 206 créditos. Detalhe em [10-costs.md](skills/russodev-anime/references/10-costs.md).

## O que tem dentro

```
skills/russodev-anime/
  SKILL.md        as duas rotas, os nove passos e as 15 regras que mudam o resultado
  references/     12 arquivos: instalação e rotas, conceito, estilo, fichas, referências
                  de câmera, composição e blockout,
                  Kling, Anime Studio, japonês, armadilhas medidas, edição, Reels, custos
  scripts/        4 ferramentas locais: portão de prompt, folha de rascunhos,
                  prova de mesmo take, comparação de sequências
  assets/         os prompts de VERA vs NINA, modelos de plano, brief, manifesto e
                  folha de composição por plano, e o blockout em Three.js
                  (grade de terços e horizonte)
examples/vera-nina/  o estudo de caso
```

## Suporte

| Área | Situação |
|---|---|
| Claude Code, apps do Claude | Suportado |
| ChatGPT (agent skills) | Suportado |
| Conector MCP da Higgsfield | Testado no filme de exemplo |
| CLI `higgsfield` | Preços conferidos; geração pela CLI não testada no filme |
| Anime Studio vídeo (Rota B) | Documentado; um teste do Russo nos artefatos do 480p |
| macOS | Testado |
| Linux | Scripts e testes rodam no CI |
| Windows | Não testado |

## Limites honestos

- Os modelos de vídeo seguem estas regras como intenção, não como contrato. Assista a todo take.
- Os números vêm de um filme, num dia. Preço e limite mudam: a skill manda cotar antes de gerar.
- A pele magenta numa tela P3 foi medida e não resolvida; a causa provável é o gerenciamento de cor do editor.
- Os scripts não geram imagem nem vídeo. Créditos e contas são seus.

## Mostre o seu

Fez um curta com ela? [Compartilhe](https://github.com/jonrusso/russodev-anime/issues/new?template=showcase.yml). Falha é tão bem-vinda quanto acerto, e quem testar a Rota B ajuda muito.

## Agradecimentos

O método da Rota B resume a documentação pública do Anime Studio e o guia da Higgsfield [How to make an anime episode with Higgsfield MCP in Claude](https://higgsfield.ai/guides/itokiri-anime), com links onde é usado. Nenhum quadro ou prompt do filme ITOKIRI está neste repositório.

Feito com Higgsfield, Kling 4.5 Preview, Premiere Pro, Three.js, FFmpeg e Pillow. Veja [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). Este projeto não tem vínculo nem aval da Higgsfield ou da Kling.

Feito por [@russodev](https://instagram.com/russodev), com Claude Code.

## Licença

Código: [Apache 2.0](LICENSE). Textos, prompts e imagens de exemplo: [CC BY 4.0](LICENSE-docs). As imagens de exemplo foram geradas com ferramentas de IA sob direção humana e são licenciadas na medida em que forem protegíveis. O que sai de serviços de terceiros segue os termos deles.

---

## English summary

**russodev-anime** is an Agent Skill for Claude Code and ChatGPT that plans, prompts, generates and edits a short anime fight film on [Higgsfield](https://go.rotasaas.com/anime-gh). It is the method behind VERA vs NINA (19.7 s, five takes, about two hours, 533.5 credits): an original cast with the style written in words, an Anime Studio style test and locked sheets, a Three.js camera blockout with speed matching at every cut, Kling 4.5 Preview References drafts at 480p in batches of five, 1080p only for the takes the edit kept, Japanese lines with a feeling, measured traps, an edit with whole takes and J and L cuts, and a 9:16 vertical made with Higgsfield's AI reframe or a new 9:16 generation, shown to the owner before anything paid is dropped. The sheets came from Higgsfield's [Anime Studio](https://higgsfield.ai/anime-studio?utm_id=vxaumh&utm_source=github&utm_medium=influencer&utm_campaign=029_anime_kling45&utm_content=russodev_029_anime_studio), which we recommend as the starting point.

It also maps Higgsfield's official Anime Studio route (`animation_studio_video`, up to 45 s, numbered shots), documented, with one artifact test by the author (its own prompt, drawings a second and a redrawn non-anime first frame cleaned up the 480p artifacts of Kling 4.5; style and palette did not), and covers the Higgsfield MCP connector, the `higgsfield` CLI and the official Higgsfield skills.

Install: `npx skills add jonrusso/russodev-anime`, or give your agent this repository's link and it will follow [INSTALL_FOR_AGENTS.md](INSTALL_FOR_AGENTS.md). Start with [the skill](skills/russodev-anime/SKILL.md) and [the case study](examples/vera-nina/CASE_STUDY.md).
