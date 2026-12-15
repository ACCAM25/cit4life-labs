# Metodologia Venture Score

## 1. Dimensões e pesos-base

| Dimensão | Peso-base |
|---|---:|
| Problema | 15 |
| Mercado | 10 |
| Solução | 10 |
| Diferenciação | 10 |
| Modelo de negócio | 10 |
| Tração | 15 |
| Escala | 10 |
| Equipe | 10 |
| Tecnologia | 5 |
| Governança | 5 |
| **Total** | **100** |

Cada dimensão recebe nota de 0 a 5. O score normalizado é:

`Venture Score = Σ(nota_i / 5 × peso_final_i)`

Arredonde somente o resultado final para uma casa decimal. Exiba notas, pesos e subtotais.

## 2. Rubrica comum de notas

- **0 = não demonstrado ou contradito:** nenhuma evidência útil, ou evidência confiável contrária.
- **1 = muito fraco:** hipótese vaga, sem validação relevante; riscos fundamentais abertos.
- **2 = inicial:** alguns sinais, mas evidência limitada, não repetível ou inconsistente.
- **3 = adequado ao estágio:** evidência coerente e suficiente para o estágio, com riscos administráveis.
- **4 = forte:** evidência independente ou longitudinal, repetibilidade e boa execução.
- **5 = excepcional:** evidência robusta, comparável e durável; vantagem clara, sem ignorar riscos.

Ausência de dado não equivale automaticamente a nota zero. Quando não houver base mínima, marque **N/A provisório**, não calcule score definitivo e mostre uma faixa possível.

## 3. Critérios por dimensão

### Problema
Severidade, frequência, urgência, custo da inação, clareza do usuário/comprador, evidência de descoberta e disposição a mudar/pagar.

### Mercado
TAM/SAM/SOM com método e fontes, crescimento, acessibilidade, timing, competição, dinâmica regulatória e concentração. Não aceite TAM “de cima para baixo” como prova de mercado capturável.

Em análises profundas, estime TAM (universo potencial), SAM (parcela atendível) e SOM (captura possível em um horizonte explícito) por produto, geografia e comprador. Prefira contas elegíveis × preço anual; documente fonte, ano, unidade, recorrência, filtros e cenário. Distinga teto teórico, gasto observado e previsão. Se faltar preço ou orçamento, dimensione em contas, apresente a sensibilidade e declare a lacuna. Para SOM use acesso, ciclo, conversão e capacidade de implantação. Elimine duplicidade entre filiais, grupos, canais e produtos.

Julgue Mercado por evidência da necessidade, dimensão, acessibilidade e orçamento da categoria. A ausência de venda própria, isoladamente, não reduz a nota de Mercado ou de Produto nem inviabiliza a tese. Evite penalizar o mesmo fato em dimensões diferentes sem evidência específica. Mercado amplo também não comprova demanda capturável pela startup.

#### Concorrência e sinais periféricos de demanda

Mapeie ofertas diretas, consultorias ou ferramentas substitutas, solução interna e possíveis parceiros de canal. Compare público, decisão atendida, geografia e modelo de compra. Considere cursos, certificações, eventos, comunidades, vagas especializadas, unidades internas, editais e contratos no tema. Para cada sinal relevante, registre fonte e data, país, público, ação observada e implicação comercial. Uma oferta publicada indica interesse de quem oferta; inscrições, turmas realizadas e repetição indicam mobilização de público; contratação e pagamentos por terceiros documentam gasto na categoria correspondente. O mesmo agente pode disputar verba e formar potenciais compradores. Distinga o interesse pela disciplina, a intenção de resolver o problema e a disposição a pagar pelo formato e preço da startup.

Considere evidências contrárias, como alternativas gratuitas consolidadas, baixa adesão ou compra exclusivamente pontual. Evite contar o mesmo evento replicado na imprensa, transferir orçamento de educação para software no TAM ou converter procura estrangeira em demanda local. Mostre como verificar a passagem entre categorias, por exemplo oferecendo um piloto operacional a uma organização que já treinou uma equipe em foresight.

### Solução
Adequação problema-solução, qualidade da proposta de valor, usabilidade, implantação, resultados mensuráveis e dependências.

### Diferenciação
Alternativas reais, vantagem defensável, switching costs, dados, distribuição, marca, IP, velocidade e risco de cópia. “Sem concorrentes” é sinal de investigação, não vantagem.

### Modelo de negócio
Quem paga, mecanismo de receita, preço, margem, recorrência, ciclo de vendas, retenção, unit economics e coerência dos incentivos.

### Tração
Use métricas apropriadas ao modelo e estágio: receita reconhecida, crescimento, retenção/coortes, uso, pipeline qualificado, conversão, pilotos pagos e qualidade da receita. Separe contratos, LOIs, pilotos, usuários e receita.

Em pré-receita, registre início da oferta, duração esperada e observada do ciclo, etapa do procedimento, responsável pela decisão, próximo marco datado e evidência que confirmaria ou contrariaria a tese. Diferencie oferta ainda não lançada, oportunidade em homologação ou compras, evidência ausente e recusas documentadas por falta de valor ou verba. Receita zero confirmada é um fato; tração pode ter evidências não financeiras. Registre sinais de intenção, pilotos e contratos no estágio correto. Havendo informação insuficiente, use N/A e confiança apropriada. Estratégia e tempo podem sustentar avanço se houver caminho plausível até a compra; atribua a incerteza ao prazo ou à conversão que dela depende.

### Escala
Capacidade de crescer com eficiência: distribuição, onboarding, operações, margem, capital necessário, infraestrutura, internacionalização e gargalos.

### Equipe
Founder-market fit, complementaridade, execução, integridade, dedicação, lacunas, capacidade de recrutamento, concentração e sucessão.

### Tecnologia
Necessidade e adequação tecnológica, arquitetura, maturidade, segurança, privacidade, dados, dívida técnica, propriedade intelectual e dependências críticas. Tecnologia sofisticada sem valor ao cliente não eleva a nota.

### Governança
Constituição societária, cap table, direitos, conselho, controles, compliance, contratos, IP, proteção de dados, relatórios e gestão de conflitos.

## 4. Ajuste por estágio

Primeiro aplique o diagnóstico em `maturidade.md`. Use multiplicadores do estágio operacional inferido e normalize para total 100. Para estágio incerto, siga as regras de cenários e ausência de evidência daquela referência.

| Dimensão | Ideia/pré-seed | Seed | Série A | Growth |
|---|---:|---:|---:|---:|
| Problema | 1,25 | 1,10 | 0,90 | 0,75 |
| Mercado | 1,10 | 1,05 | 1,00 | 0,95 |
| Solução | 1,20 | 1,10 | 1,00 | 0,90 |
| Diferenciação | 0,90 | 1,00 | 1,10 | 1,15 |
| Modelo | 0,80 | 1,00 | 1,15 | 1,20 |
| Tração | 0,55 | 0,90 | 1,25 | 1,35 |
| Escala | 0,70 | 0,90 | 1,15 | 1,30 |
| Equipe | 1,30 | 1,15 | 1,00 | 0,90 |
| Tecnologia | 1,00 | 1,00 | 1,00 | 1,00 |
| Governança | 0,65 | 0,85 | 1,10 | 1,30 |

Esses multiplicadores são uma política inicial do Venture Lens, não um padrão científico. O analista pode alterá-los com justificativa explícita.

## 5. Ajuste por perspectiva

Depois do estágio, aplique os multiplicadores abaixo e normalize novamente para 100:

| Dimensão | Investidor | Fundador | Parceiro corporativo | Aceleradora |
|---|---:|---:|---:|---:|
| Problema | 1,00 | 1,15 | 1,15 | 1,15 |
| Mercado | 1,10 | 1,00 | 0,85 | 1,00 |
| Solução | 0,95 | 1,10 | 1,20 | 1,10 |
| Diferenciação | 1,15 | 1,10 | 1,00 | 0,95 |
| Modelo | 1,10 | 1,15 | 0,95 | 1,00 |
| Tração | 1,20 | 1,00 | 1,05 | 0,85 |
| Escala | 1,15 | 1,10 | 1,05 | 0,90 |
| Equipe | 1,00 | 1,00 | 0,95 | 1,25 |
| Tecnologia | 0,90 | 0,90 | 1,20 | 0,90 |
| Governança | 1,05 | 0,85 | 1,30 | 0,90 |

Fórmula: `peso_bruto_i = peso_base_i × mult_estágio_i × mult_perspectiva_i`; `peso_final_i = 100 × peso_bruto_i / Σ pesos_brutos`.

Para leitura multidisciplinar, calcule quatro scores independentes. Não faça média única salvo solicitação; se fizer, declare os pesos das perspectivas.

## 6. Evidência e confiança

Classifique evidências:

- **A:** fonte primária verificável, contrato/extrato/dataset auditável ou confirmação independente direta;
- **B:** documento interno consistente, com rastreabilidade e data;
- **C:** declaração da administração, material comercial ou estimativa com suporte parcial;
- **D:** hipótese, fonte secundária fraca, anedota ou dado não verificável.

Avalie confiança por dimensão em 0–100 considerando:

- qualidade/proveniência: 35%;
- cobertura dos critérios: 25%;
- atualidade: 15%;
- consistência entre fontes: 15%;
- independência: 10%.

Faixas: 80–100 alta; 60–79 moderada; 40–59 baixa; abaixo de 40 muito baixa. O score geral de confiança é a média ponderada pelos pesos finais. Não multiplique automaticamente score por confiança; reporte ambos e, opcionalmente, uma faixa de sensibilidade.

## 7. Interpretação

Faixas descritivas, nunca decisões automáticas:

- 80–100: muito forte para a perspectiva e estágio, sujeito à diligência;
- 65–79,9: forte, com pontos relevantes a validar;
- 50–64,9: promissor, mas com riscos/lacunas materiais;
- 35–49,9: frágil ou prematuro;
- 0–34,9: fundamentos insuficientes ou riscos críticos.

Sempre combine score, confiança, red flags, termos e adequação estratégica.
