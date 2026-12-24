# Cit4Life Labs

**O laboratório de IA da [Cit4Life](https://www.cit4life.com).** Ferramentas de inteligência artificial para consultoria, estratégia, vendas, cidades e setor público, em português, gratuitas para usar no Claude.

Cada ferramenta é uma *skill*: um conjunto de instruções e métodos que o Claude segue quando o assunto aparece na conversa.

## Ferramentas por tópico

### Startups e Investimento
| Ferramenta | O que faz |
|---|---|
| **Venture Lens** | Analisa startups com o Venture Score: 10 dimensões, pesos por estágio e por perspectiva, evidência e confiança separadas. |
| **MENTOR-IA** | Mentoria de negócios em modo socrático e trilha exploratória de prontidão para IA, inspirada na metodologia AIra. |

### Estratégia e Negócios
| Ferramenta | O que faz |
|---|---|
| **Análise de Negócio** | Avalia o projeto de um cliente, cruza com o mercado e propõe uma abordagem de solução. |
| **Consultor de Estratégias Empresariais** | Aplica BSC, SWOT, PESTEL, OKRs, SMART, Porter e Ishikawa a desafios reais. |

### Comercial e Posicionamento
| Ferramenta | O que faz |
|---|---|
| **Mentor CAMPO** | Transforma sua trajetória em narrativa de autoridade: diagnóstico, pitch, headline e Sobre do LinkedIn. |
| **Sherlok** | Mostra se você está negociando com quem decide e como avançar. |
| **Consultor de Vendas** | Qualifica oportunidades com SPIN e MEDDIC e monta a estratégia de abordagem. |
| **Lead Analyzer Cit4Life** | Indica quais áreas de solução da Cit4Life fazem sentido para uma empresa. |

### Cidades e Território
| Ferramenta | O que faz |
|---|---|
| **City4Life** | Estrutura a integração de sistemas urbanos fragmentados com o framework MIUM. |
| **Cidades Conscientes** | Apoia prefeituras na estruturação de projetos urbanos com o Framework ARCHER. |
| **Consulta Mercado Transporte** | Pesquisa de mercado em transportes, mobilidade e ESG, por modal. |

### Setor Público
| Ferramenta | O que faz |
|---|---|
| **Analista de Edital** | Leitura estruturada de editais (Lei 14.133/2021) com pontos de atenção e checklist. |
| **Análise de Atestados** | Analisa atestados de capacidade técnica com base apenas no documento enviado. |

### Técnico e Setorial
| Ferramenta | O que faz |
|---|---|
| **SmartGD** | Dúvidas técnicas, regulatórias e de mercado sobre geração distribuída no Brasil. |
| **Buildr** | Assistente de compras e orçamento para obras e reformas. |

### Riscos e Mudança
| Ferramenta | O que faz |
|---|---|
| **Risk Intelligence Copilot** | Identifica e mitiga riscos de transformação organizacional e adoção de tecnologia. |

## Como instalar

### No site ou no app do Claude para computador
1. Acesse o [site do Cit4Life Labs](https://accam25.github.io/cit4life-labs/), escolha a ferramenta e clique em **Baixar**. Os mesmos arquivos estão na pasta [`docs/downloads/`](docs/downloads/).
2. No Claude, abra **Configurações > Capacidades** e ative a execução de código e criação de arquivos (*Code execution and file creation*), se ainda não estiver ativa.
3. Abra **Plugins** no menu lateral, ou acesse [claude.ai/plugins](https://claude.ai/plugins).
4. Clique em **Adicionar** (*Add*), depois em **Enviar plugin** (*Upload plugin*), e escolha o `.zip` da ferramenta, sem extrair.
5. Confira se ela aparece em **Seus plugins** (*Your plugins*), abra uma conversa e peça o que precisa.

Se o seu menu ainda mostra **Personalizar** (*Customize*), abra **Customize > Skills**, clique em **+**, em **Create skill** e em **Upload a skill**.

Em contas Team e Enterprise, o administrador pode precisar liberar o envio. Referência: [Central de Ajuda do Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

### Pacote completo
O arquivo `cit4life-labs-todas.zip` reúne os `.zip` individuais das 16 ferramentas e um `LEIA-ME.txt`. **Não envie o pacote inteiro ao Claude**: extraia o pacote no computador e envie, um por vez, o `.zip` de cada ferramenta que quiser usar, repetindo o passo 4.

### No Claude Code
Adicione o catálogo e instale os tópicos que quiser:

```
/plugin marketplace add ACCAM25/cit4life-labs
/plugin install cit4life-startups@cit4life-labs
```

Tópicos disponíveis: `cit4life-startups`, `cit4life-estrategia`, `cit4life-comercial`, `cit4life-cidades`, `cit4life-setor-publico`, `cit4life-setorial`, `cit4life-riscos`.

## Site do Cit4Life Labs

A página pública fica na pasta `docs/` e é servida pelo GitHub Pages: em **Settings > Pages**, escolha a branch `main` e a pasta `/docs`.

Para atualizar o site depois de mudar uma skill ou o `catalog.json`, rode:

```bash
python3 scripts/build.py
```

O script valida as skills e o catálogo, gera os zips em `dist/` e copia tudo para `docs/downloads/`. Antes de publicar, troque `ACCAM25` no `catalog.json` pelo seu usuário do GitHub.

## Avisos

As ferramentas apoiam a análise e a decisão, mas não substituem parecer jurídico, contábil, técnico, regulatório ou de investimento por profissionais habilitados. Confira fontes e números antes de usá-los.

## Fale com a Cit4Life

Quer aplicar essas metodologias com acompanhamento? Acesse [www.cit4life.com](https://www.cit4life.com).

## Licença

Conteúdo licenciado sob [Creative Commons Atribuição 4.0 (CC BY 4.0)](LICENSE). Pode usar e adaptar, citando Cit4Life Labs.

Curadoria de Augusto Archer.
