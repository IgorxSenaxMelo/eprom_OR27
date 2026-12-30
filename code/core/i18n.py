"""Interface texts in English (the key) and Portuguese.

``tr`` translates interface texts; ``tr_msg`` translates the messages produced
by the core (validation, configuration, errors), which are written in English.
"""

from __future__ import annotations
import re

PT = {
    # vocabulary
    "yes": "sim", "no": "não", "High": "Alta", "Medium": "Média", "Low": "Baixa",
    "Ordinal": "Ordinal", "Continuous": "Contínuo", "Maximize": "Maximizar", "Minimize": "Minimizar",
    "strong": "forte", "moderate": "moderada", "weak": "fraca", "n/a": "n/d",
    "Position": "Posição", "Tied": "Empate", "Alternative": "Alternativa", "Alternatives": "Alternativas",
    "Criterion": "Critério", "Criteria": "Critérios", "Decision maker": "Decisor", "Decision makers": "Decisores",
    "Weight": "Peso", "Weights": "Pesos", "Group": "Grupo", "Scale": "Escala", "Current": "Atual", "Suggested": "Sugerido", "Why": "Motivo",
    "Threshold": "Limiar", "Class": "Classe", "Removed": "Retirado", "Selected": "Selecionadas", "Table": "Tabela", "Run": "Rodar",
    "Sheet": "Aba", "Cell": "Célula", "Problem": "Problema", "Example": "Exemplo", "Objective": "Objetivo",
    "Description": "Descrição", "Seed": "Semente", "Mandatory": "Obrigatórias", "Excluded": "Excluídas",
    "Attribute precision": "Precisão do atributo", "Weight confidence": "Confiança do peso",
    "Configuration": "Configuração", "Ranking": "Ranking", "Evaluations": "Avaliações",
    "Data type": "Tipo de dado", "Direction": "Direção", "Ordinal scale": "Escala ordinal",
    "Preference function": "Função de preferência", "original unit": "unidade original",
    "q — indifference": "q — indiferença", "p — preference": "p — preferência",
    # excel sheets
    "PROMETHEE I": "PROMETHEE I", "Phi by decision maker": "Phi por decisor", "Decision-maker weights": "Pesos dos decisores", "Fuzzy weights": "Pesos fuzzy",
    # validation
    "🔎 Input validation — {e} error(s), {w} warning(s), {i} note(s)": "🔎 Validação dos dados — {e} erro(s), {w} aviso(s), {i} nota(s)",
    # fill on screen
    "Fill on screen": "Preencher na tela",
    "What you type lives only in this browser session. Download the workbooks at the end to keep it.": "O que você digita fica só nesta sessão do navegador. Baixe as planilhas no fim para não perder.",
    "Continue from saved workbooks": "Continuar de planilhas salvas",
    "Evaluation workbook": "Planilha de avaliações", "FAHP-Express workbook": "Planilha FAHP-Express",
    "Load into the form": "Carregar no formulário",
    "Decision makers (one per line)": "Decisores (um por linha)", "Criteria (one per line)": "Critérios (um por linha)",
    "{what}: repeated names.": "{what}: há nomes repetidos.",
    "Decision-maker names: up to 31 characters, without [ ] : * ? / \\": "Nomes dos decisores: até 31 caracteres, sem [ ] : * ? / \\",
    "Enter at least one decision maker, two criteria and two alternatives.": "Informe pelo menos um decisor, dois critérios e duas alternativas.",
    "Importance of the criteria": "Importância dos critérios",
    "Most important criterion (reference)": "Critério mais importante (referência)",
    "The reference is ... than this criterion": "A referência é ... que este critério",
    "How sure you are of the EVALUATIONS on this criterion.": "Quanta certeza você tem das AVALIAÇÕES neste critério.",
    "How sure you are of the IMPORTANCE of this criterion.": "Quanta certeza você tem da IMPORTÂNCIA deste critério.",
    "{n} cell(s) still empty. The analysis is enabled when everything is filled.": "Ainda há {n} célula(s) vazia(s). A análise é liberada quando tudo estiver preenchido.",
    "⬇️ Evaluation workbook": "⬇️ Planilha de avaliações", "⬇️ FAHP-Express workbook": "⬇️ Planilha FAHP-Express",
    # inputs
    "▶ Load the example": "▶ Carregar exemplo",
    "Choice of a honeymoon destination: 4 alternatives, 8 criteria, 2 decision makers, already configured.": "Escolha do destino de lua de mel: 4 alternativas, 8 critérios e 2 decisores, já configurado.",
    "⬇️ Evaluation template": "⬇️ Modelo de avaliações", "⬇️ FAHP-Express template": "⬇️ Modelo FAHP-Express",
    "1. Inputs": "1. Dados", "Where do the data come from?": "De onde vêm os dados?", "Upload workbooks": "Enviar planilhas",
    # configuration
    "{e} decision maker(s) · {a} alternatives · {c} criteria": "{e} decisor(es) · {a} alternativas · {c} critérios",
    "2. Criteria": "2. Critérios",
    "Type, scale and direction were guessed from the data. Check them.": "Tipo, escala e direção foram deduzidos dos dados. Confira.",
    "💾 Save / load configuration": "💾 Salvar / carregar configuração", "Load configuration (.json)": "Carregar configuração (.json)",
    "Differences up to q are ignored. Use the criterion's own unit.": "Diferenças até q são ignoradas. Use a unidade do próprio critério.",
    "From p on, the preference is complete. Use the criterion's own unit.": "A partir de p, a preferência é total. Use a unidade do próprio critério.",
    "{c}: p must be greater than q.": "{c}: p precisa ser maior que q.",
    "⚖️ Decision-maker weights (optional)": "⚖️ Pesos dos decisores (opcional)",
    "Equal by default. Zero leaves the decision maker out of everything.": "Iguais por padrão. Zero retira o decisor de toda a análise.",
    "At least one decision maker needs a weight greater than zero.": "Pelo menos um decisor precisa de peso maior que zero.",
    "3. Run": "3. Rodar", "▶ Run E-PROM": "▶ Rodar E-PROM",
    "The FAHP-Express workbook is missing or has errors.": "A planilha FAHP-Express não foi enviada ou tem erros.",
    "⬇️ Save current configuration": "⬇️ Salvar configuração atual",
    "{c}: with U-shape and q = 0 (the starting value), any difference counts as full preference, even the smallest one. Set q and p, use the threshold assistant or load your configuration.": "{c}: com U-shape e q = 0 (o valor inicial), qualquer diferença conta como preferência total, até a menor. Defina q e p, use o assistente de limiares ou carregue a sua configuração.",
    "Calculated with: {c}": "Calculado com: {c}",
    "The ranking puts {a} first, but in the simulations {b} is first more often ({x}% against {y}%). The 1st place is not stable: present them as close alternatives and see which settings change it.": "O ranking põe {a} em 1º, mas nas simulações {b} fica em 1º mais vezes ({x}% contra {y}%). O 1º lugar não é estável: apresente-as como alternativas próximas e veja quais ajustes mudam isso.",
    # assistant
    "🧭 Threshold assistant — suggested q and p": "🧭 Assistente de limiares — sugestões de q e p",
    "Starting points from your data and precision. Continuous: q covers the fuzzy width of two equal values, p is the 75th percentile of the differences. Ordinal: q and p at the 25th / 75th percentiles. Review them before applying.": "Pontos de partida calculados dos seus dados e da precisão. Contínuo: q cobre a largura fuzzy de dois valores iguais e p é o percentil 75 das diferenças. Ordinal: q e p nos percentis 25 e 75. Revise antes de aplicar.",
    "Preview the preference function of": "Ver a função de preferência de",
    "Difference between two alternatives": "Diferença entre duas alternativas",
    "Criteria to update": "Critérios a atualizar",
    "Apply suggestions to the selected criteria": "Aplicar as sugestões aos critérios escolhidos",
    "Some values do not match the configured data types / scales. Fix the data or the configuration.": "Alguns valores não combinam com o tipo ou a escala configurados. Corrija os dados ou a configuração.",
    "📘 User guide": "📘 Guia do usuário",
    "⚠️ The data or the configuration changed after the last run. The results below are from the PREVIOUS run: click Run E-PROM to update them.": "⚠️ Os dados ou a configuração mudaram depois da última execução. Os resultados abaixo são da execução ANTERIOR: clique em Rodar E-PROM para atualizar.",
    # tabs
    "🏆 Ranking": "🏆 Ranking", "🔍 Why": "🔍 Por quê", "🧪 Robustness": "🧪 Robustez", "🎯 Decide": "🎯 Decidir", "📄 Report": "📄 Relatório",
    # ranking tab
    "⬇️ Download results as Excel": "⬇️ Baixar resultados em Excel",
    "Who outranks whom (PROMETHEE I)": "Quem supera quem (PROMETHEE I)",
    "Read the row against the column: P outranks · P- is outranked · I indifferent · R incomparable.": "Leia a linha em relação à coluna: P supera · P- é superada · I indiferente · R incomparável.",
    "Positions by decision maker": "Posições por decisor",
    "Criterion weights (FAHP-Express)": "Pesos dos critérios (FAHP-Express)",
    "Bars: group weight. Vertical lines: full fuzzy range [a, d] of the group weight, narrower with High weight confidence.": "Barras: peso do grupo. Linhas verticais: faixa fuzzy completa [a, d] do peso do grupo, mais estreita quando a confiança do peso é Alta.",
    "uncertainty of the evaluations": "incerteza das avaliações", "uncertainty of the importance": "incerteza da importância",
    "Configuration and fuzzy weights": "Configuração e pesos fuzzy",
    # why tab
    "Contribution of each criterion": "Contribuição de cada critério",
    "Positive bars help the alternative, negative bars hurt it. The diamond is the net flow Φ; defuzzification is not exactly additive, so small differences are normal.": "Barras positivas ajudam a alternativa e negativas prejudicam. O losango é o fluxo líquido Φ; a defuzzificação não é exatamente aditiva, então pequenas diferenças são normais.",
    "Contribution to Φ": "Contribuição para Φ",
    "Compare two alternatives": "Comparar duas alternativas", "Choose two different alternatives.": "Escolha duas alternativas diferentes.",
    "Blue favours A ({a}), red favours B ({b}).": "Azul favorece A ({a}); vermelho favorece B ({b}).",
    "Mean value A": "Valor médio A", "Mean value B": "Valor médio B",
    "Agreement among decision makers": "Concordância entre os decisores", "Lowest mean Spearman": "Menor Spearman médio",
    "Low agreement with the others: {names}. Consider discussing the judgments before aggregating.": "Baixa concordância com os demais: {names}. Vale discutir os julgamentos antes de agregar.",
    "Spearman correlation between rankings": "Correlação de Spearman entre os rankings",
    "Kendall W: below 0.3 weak, 0.3–0.6 moderate, above 0.6 strong.": "Kendall W: abaixo de 0,3 fraca; de 0,3 a 0,6 moderada; acima de 0,6 forte.",
    "Net flow Φ by decision maker": "Fluxo líquido Φ por decisor",
    # robustness tab
    "q and p": "q e p", "Remove one": "Retirar um",
    "One criterion gains or loses importance while the others keep their proportions. A narrow range means the result is sensitive to that weight.": "Um critério ganha ou perde importância e os outros mantêm suas proporções. Faixa estreita indica que o resultado é sensível àquele peso.",
    "Current weight": "Peso atual", "Full ranking unchanged between": "Ranking completo não muda entre", "1st place unchanged between": "1º lugar não muda entre",
    "Weight of {c}": "Peso de {c}",
    "Each threshold is moved alone, with all the others fixed. If a small change in q or p already changes the ranking, justify that value carefully.": "Cada limiar varia sozinho, com os demais fixos. Se uma pequena mudança em q ou p já altera o ranking, justifique bem esse valor.",
    "No criterion uses q or p.": "Nenhum critério usa q ou p.", "Range tested": "Faixa testada",
    "Repeats the analysis without each decision maker, and without each alternative (rank reversal).": "Repete a análise sem cada decisor e sem cada alternativa (reversão de ranking).",
    "Without one decision maker": "Sem um decisor", "Same full ranking": "Mesmo ranking completo", "Same 1st place": "Mesmo 1º lugar",
    "It needs at least two decision makers with weight greater than zero.": "São necessários pelo menos dois decisores com peso maior que zero.",
    "Without one alternative (rank reversal)": "Sem uma alternativa (reversão de ranking)", "Pairs that change order": "Pares que trocam de ordem",
    "It needs at least three alternatives.": "São necessárias pelo menos três alternativas.",
    # Monte Carlo
    "Repeats the analysis many times with varied data and weights, and shows how often each result appears.": "Repete a análise muitas vezes variando dados e pesos e mostra com que frequência cada resultado aparece.",
    "Variation of {c} (± %)": "Variação de {c} (± %)",
    "Draw the panel; each decision maker keeps their own weights (recommended)": "Sortear o painel; cada decisor mantém os próprios pesos (recomendado)",
    "Do not vary the weights": "Não variar os pesos",
    "Mean weight for everyone (E-PROM 8, to reproduce old results)": "Peso médio para todos (E-PROM 8, para reproduzir resultados antigos)",
    "Independent per criterion (legacy)": "Independente por critério (legado)",
    "Draw any decision maker's answer (default)": "Sortear a resposta de qualquer decisor (padrão)",
    "Each decision maker keeps their own answers": "Cada decisor mantém as próprias respostas",
    "Ordinal answers": "Respostas ordinais",
    "Drawing any answer combines one person's ratings with another person's weights, so the simulated mean can move away from the ranking. Keeping own answers avoids that, but with few decision makers there is little variation.": "Sortear qualquer resposta combina notas de uma pessoa com pesos de outra, então a média simulada pode se afastar do ranking. Manter as próprias respostas evita isso, mas com poucos decisores há pouca variação.",
    "Number of simulations": "Número de simulações", "Simulating...": "Simulando...", "▶ Run Monte Carlo": "▶ Rodar Monte Carlo",
    "The settings changed after this simulation. Run it again to update.": "Os ajustes mudaram depois desta simulação. Rode de novo para atualizar.",
    "{n} simulations · seed {s}": "{n} simulações · semente {s}",
    "Position in the ranking": "Posição no ranking", "Mean position": "Posição média", "Position SD": "DP da posição", "1st place (%)": "1º lugar (%)",
    "Mean Φ": "Φ médio", "SD of Φ": "DP de Φ", "Mean Phi": "Phi médio", "SD of Phi": "DP de Phi",
    "Chance of each position (%)": "Chance de cada posição (%)",
    "How often the row outranks the column (%)": "Com que frequência a linha supera a coluna (%)",
    "Weights in the simulations": "Pesos nas simulações", "⬇️ Download (CSV)": "⬇️ Baixar (CSV)",
    # decide tab
    "Sort into classes (FlowSort)": "Separar em classes (FlowSort)", "Choose a set (PROMETHEE V)": "Escolher um conjunto (PROMETHEE V)",
    "Classes are separated by **limiting profiles**: reference values written in the same units as your data. Each alternative falls into the class whose boundaries enclose its net flow.": "As classes são separadas por **perfis-limite**: valores de referência nas mesmas unidades dos seus dados. Cada alternativa cai na classe cujos limites cercam o seu fluxo líquido.",
    "Number of classes": "Número de classes", "Class {i}": "Classe {i}", " (best)": " (melhor)", " (worst)": " (pior)",
    "One row per boundary, from the worst (P1) to the best. The suggested values are quantiles of your data; ordinal values must be integers.": "Uma linha por limite, do pior (P1) ao melhor. Os valores sugeridos são quantis dos seus dados; valores ordinais precisam ser inteiros.",
    "Reset profiles": "Restaurar perfis", "Also estimate the chance of each class (uses the Monte Carlo settings)": "Estimar também a chance de cada classe (usa os ajustes do Monte Carlo)",
    "▶ Classify": "▶ Classificar",
    "The profiles are not in increasing order: each one must be better than the previous one, otherwise the classes are ill-defined.": "Os perfis não estão em ordem crescente: cada um precisa ser melhor que o anterior, senão as classes ficam mal definidas.",
    "Class by {dm}": "Classe por {dm}",
    "Finds the best **set** of alternatives within budgets and limits (exact integer programming).": "Encontra o melhor **conjunto** de alternativas dentro de orçamentos e limites (programação inteira exata).",
    "Net flow (classic PROMETHEE V)": "Fluxo líquido (PROMETHEE V clássico)", "Shifted net flow (Φ minus the lowest Φ)": "Fluxo líquido deslocado (Φ menos o menor Φ)",
    "With the classic objective only alternatives with positive Φ add value, so the set is often small. The shifted objective lets the budget decide the size.": "No objetivo clássico só alternativas com Φ positivo somam valor, então o conjunto costuma ser pequeno. No deslocado, o orçamento decide o tamanho.",
    "Criteria with a budget": "Critérios com orçamento", "Budget — {c} (all alternatives: {v})": "Orçamento — {c} (todas as alternativas: {v})",
    "Minimum number": "Número mínimo", "Maximum number": "Número máximo", "▶ Find the best set": "▶ Encontrar o melhor conjunto",
    "No set satisfies all the limits. Relax a budget or a number.": "Nenhum conjunto atende a todos os limites. Afrouxe um orçamento ou um número.",
    "Total value": "Valor total", "Just following the ranking": "Só seguindo o ranking", "{c}: {u} used of {b}": "{c}: {u} usados de {b}",
    "Best set": "Melhor conjunto", "Following the ranking": "Seguindo o ranking",
    # report
    "The PDF includes what was run in this session:": "O PDF inclui o que foi rodado nesta sessão:",
    "Ranking, configuration, weights, contributions, sensitivity to weights and to q / p": "Ranking, configuração, pesos, contribuições, sensibilidade aos pesos e a q / p",
    "Remove one (Robustness tab)": "Retirar um (aba Robustez)", "Monte Carlo (Robustness tab)": "Monte Carlo (aba Robustez)",
    "Classes (Decide tab)": "Classes (aba Decidir)", "Set of alternatives (Decide tab)": "Conjunto de alternativas (aba Decidir)",
    "Append the configuration file (reproducibility)": "Anexar o arquivo de configuração (reprodutibilidade)",
    "Generate report": "Gerar relatório", "⬇️ Download PDF report": "⬇️ Baixar relatório em PDF",
    "E-PROM report": "Relatório E-PROM", "Page {n}": "Página {n}", "E-PROM — Analysis report": "E-PROM — Relatório de análise",
    "{e} decision maker(s) ({names}), {a} alternatives, {c} criteria. The weights come from FAHP-Express and stay fuzzy; the alternatives are ranked by the defuzzified net flow of Fuzzy PROMETHEE.": "{e} decisor(es) ({names}), {a} alternativas, {c} critérios. Os pesos vêm do FAHP-Express e permanecem fuzzy; as alternativas são ordenadas pelo fluxo líquido defuzzificado do Fuzzy PROMETHEE.",
    "Tied alternatives share the same position.": "Alternativas empatadas dividem a mesma posição.",
    "Net flow (Phi) by alternative": "Fluxo líquido (Phi) por alternativa",
    "PROMETHEE I (row against column): P outranks, P- is outranked, I indifferent, R incomparable": "PROMETHEE I (linha em relação à coluna): P supera, P- é superada, I indiferente, R incomparável",
    "Reference criteria": "Critérios de referência",
    "Defuzzification is not exactly additive, so the sum can differ slightly from Phi.": "A defuzzificação não é exatamente aditiva, então a soma pode diferir um pouco de Phi.",
    "Sensitivity to the weights": "Sensibilidade aos pesos", "Sensitivity to q and p": "Sensibilidade a q e p",
    "Each threshold is moved alone, with all the others fixed.": "Cada limiar varia sozinho, com os demais fixos.",
    "Classes (FlowSort)": "Classes (FlowSort)", "Limiting profiles (worst boundary first)": "Perfis-limite (do pior para o melhor)",
    "Set of alternatives (PROMETHEE V)": "Conjunto de alternativas (PROMETHEE V)", "Configuration file": "Arquivo de configuração",
}

# (pattern of the English core message, Portuguese template). Tried in order;
# captured groups are translated recursively when they are messages themselves.
_MSG = [(re.compile(a, re.S), b) for a, b in [
    (r"The file could not be opened as \.xlsx: (.*)", r"O arquivo não pôde ser aberto como .xlsx: {0}"),
    (r"No decision-maker sheet found.*", r"Nenhuma aba de decisor encontrada (abas Guia, _Lists e Instruções são ignoradas)."),
    (r"Header row not found: expected 'ID'.*", r"Cabeçalho não encontrado: esperado 'ID' na coluna A e 'Descrição' na coluna B."),
    (r"Header row not found: expected 'Criteria'.*", r"Cabeçalho não encontrado: esperado 'Critérios' na coluna A, seguido dos nomes dos critérios."),
    (r"No criterion columns found\.", r"Nenhuma coluna de critério encontrada."),
    (r"Duplicated criterion name: '(.*)'\.", r"Nome de critério repetido: '{0}'."),
    (r"Missing alternative ID\.", r"Falta o ID da alternativa."),
    (r"Empty value for '(.*)' \(alternative (.*)\)\.", r"Valor vazio em '{0}' (alternativa {1})."),
    (r"Non-numeric value (.*) for '(.*)'\.", r"Valor não numérico {0} em '{1}'."),
    (r"At least two alternatives are required\.", r"São necessárias pelo menos duas alternativas."),
    (r"Duplicated alternative IDs\.", r"IDs de alternativa repetidos."),
    (r"Criteria differ from sheet '(.*)' \((.*)\)\.", r"Critérios diferentes da aba '{0}' ({1})."),
    (r"Alternative IDs differ from sheet '(.*)'\.", r"IDs das alternativas diferentes da aba '{0}'."),
    (r"Only one decision maker:.*", r"Só há um decisor: concordância e retirada de decisores não estarão disponíveis."),
    (r"The FAHP-Express workbook has (\d+) decision-maker sheets but the evaluation workbook has (\d+)\.", r"A planilha FAHP-Express tem {0} abas de decisor, mas a de avaliações tem {1}."),
    (r"Sheet names differ between the two workbooks;.*", r"Os nomes das abas diferem entre as duas planilhas; os decisores serão pareados pela posição. Renomeie as abas igualmente para parear pelo nome."),
    (r"Criteria differ from the evaluation workbook \((.*)\)\.", r"Critérios diferentes da planilha de avaliações ({0})."),
    (r"Row 'Comparison with reference' not found\.", r"Linha 'Comparação com referência' não encontrada."),
    (r"Row 'Attribute precision' not found.*", r"Linha 'Precisão do atributo' não encontrada: todos os critérios usarão precisão Alta."),
    (r"The first criterion \('(.*)'\) is the reference and must be.*", r"O primeiro critério ('{0}') é a referência e precisa ser 'Igual importância' (1)."),
    (r"Values below 1:.*Affected: (.*)", r"Valores abaixo de 1: a referência precisa ser o critério mais importante. Mova-o para a primeira coluna. Afetados: {0}"),
    (r"The ratio between two criteria would exceed 9.*", r"A razão entre dois critérios passaria de 9 (limite de Saaty); reduza o maior valor."),
    (r"Decision makers use different reference criteria \((.*)\)\. This is supported\.", r"Os decisores usam critérios de referência diferentes ({0}). Isso é aceito."),
    (r"Unrecognized FAHP-Express comparison value: (.*)\.", r"Comparação FAHP-Express não reconhecida: {0}."),
    (r"(?:Empty|NaN/inf) value in the FAHP-Express comparison row\.", r"Valor vazio ou inválido na linha de comparação do FAHP-Express."),
    (r"Unrecognized precision (.*)\. Use High.*", r"Nível não reconhecido: {0}. Use Alta, Média ou Baixa."),
    (r"'(.*)', alternative (.*): value (.*) is not an integer in the 1-(\d) ordinal scale\.", r"'{0}', alternativa {1}: o valor {2} não é um inteiro na escala ordinal 1–{3}."),
    (r"'(.*)': zero values have no fuzzy width.*", r"'{0}': valores iguais a zero não têm largura fuzzy (a precisão não os afeta)."),
    (r"'(.*)': negative values found.*", r"'{0}': há valores negativos; confira a direção da preferência."),
    (r"Criterion '(.*)' is not in the configuration file; defaults kept\.", r"O critério '{0}' não está no arquivo de configuração; valores padrão mantidos."),
    (r"Criterion '(.*)': invalid saved settings; defaults kept\.", r"Critério '{0}': configuração salva inválida; valores padrão mantidos."),
    (r"Saved criteria not in the current workbook were ignored: (.*)", r"Critérios salvos que não estão na planilha atual foram ignorados: {0}"),
    (r"The file is not valid JSON: (.*)", r"O arquivo não é um JSON válido: {0}"),
    (r"This does not look like an E-PROM configuration file\.", r"Este arquivo não parece ser uma configuração do E-PROM."),
    (r"Invalid configuration:.*", r"Configuração inválida."),
    (r"Fill every cell of the limiting profiles\.", r"Preencha todas as células dos perfis-limite."),
    (r"An alternative cannot be both mandatory and excluded\.", r"Uma alternativa não pode ser obrigatória e excluída ao mesmo tempo."),
    (r"The minimum number of alternatives exceeds the maximum\.", r"O número mínimo de alternativas é maior que o máximo."),
    (r"Reconstructed comparison (.*) is outside.*", r"A comparação reconstruída {0} está fora da escala de Saaty (1/9 a 9)."),
    (r"Criterion (\d+): (.*)", r"Critério {0}: {1}"),
    (r"Ordinal value (.*) is not an integer\.", r"O valor ordinal {0} não é inteiro."),
    (r"Ordinal value (.*) is outside the scale 1-(\d)\.", r"O valor ordinal {0} está fora da escala 1–{1}."),
    (r"q = fuzzy width of two equal values \(about 2 x (.*?) x (.*?) = (.*?)\); p = 75th percentile of the pairwise differences \((.*?)\), at least 2q\.", r"q = largura fuzzy de dois valores iguais (cerca de 2 × {0} × {1} = {2}); p = percentil 75 das diferenças ({3}), no mínimo 2q."),
    (r"q / p at the 25th / 75th percentiles of the pairwise differences \(scale 1-(\d)\); differences up to (.*?) are indifference, above (.*?) a strict preference\.", r"q / p nos percentis 25 / 75 das diferenças (escala 1–{0}); até {1} é indiferença, acima de {2} é preferência estrita."),
    (r"'([^']*)': (.*)", r"'{0}': {1}"),
]]


def tr(text, lang="en", **kw):
    out = PT.get(text, text) if lang == "pt" else text
    return out.format(**kw) if kw else out


def tr_msg(text, lang="en"):
    if lang != "pt":
        return text
    for pattern, template in _MSG:
        m = pattern.fullmatch(text)
        if m:
            groups = [tr_msg(g, lang).replace("missing: ", "faltam: ").replace("extra: ", "a mais: ") for g in m.groups()]
            return template.format(*groups)
    return text
