import streamlit as st
import anthropic
from datetime import datetime

st.set_page_config(page_title="AI Opportunity Finder", page_icon="🤖", layout="wide")

# Header
st.title("🤖 Mapeador de Oportunidades de IA")
st.caption("**Identifique onde IA pode otimizar processos de RH na sua empresa**")

st.markdown("---")

# Introdução
st.markdown("""
### 👋 Bem-vindo!

Esta ferramenta identifica **oportunidades de IA** para otimizar processos de RH.

**Como funciona:**
1. Selecione os processos que sua equipe gerencia
2. Indique volumes e desafios atuais
3. Receba 3 recomendações priorizadas de IA com ROI estimado
""")

st.markdown("---")

# SEÇÃO 1: Informações da Empresa
st.markdown("### 🏢 Parte 1: Sobre sua Empresa")

col1, col2 = st.columns(2)

with col1:
    nome_empresa = st.text_input(
        "Nome da Empresa",
        placeholder="Ex: Tech Solutions LTDA"
    )
    
    setor_empresa = st.selectbox(
        "Setor de Atuação",
        ["Tecnologia", "Varejo/E-commerce", "Serviços", "Indústria/Manufatura",
         "Saúde", "Educação", "Financeiro", "Logística", "Agronegócio", "Outro"]
    )

with col2:
    num_colaboradores = st.number_input(
        "👥 Número total de colaboradores",
        min_value=10,
        max_value=100000,
        value=500,
        step=10
    )
    
    tamanho_equipe_rh = st.number_input(
        "👔 Tamanho da equipe de RH",
        min_value=1,
        max_value=1000,
        value=10,
        step=1
    )

st.markdown("---")

# SEÇÃO 2: Processos de RH
st.markdown("### 📋 Parte 2: Processos do RH")

processos_rh = st.multiselect(
    "Quais processos sua área de RH gerencia? (selecione todos que se aplicam)",
    [
        "Recrutamento e Seleção (R&S)",
        "Onboarding de novos colaboradores",
        "Treinamento e Desenvolvimento (T&D)",
        "Avaliação de Performance",
        "Atendimento ao Colaborador (RH Service Desk)",
        "Gestão de Benefícios",
        "Folha de Pagamento",
        "Offboarding e Exit Interviews",
        "Comunicação Interna",
        "People Analytics / Relatórios",
        "Gestão de Talentos e Sucessão",
        "Diversidade e Inclusão"
    ]
)

st.markdown("---")

# SEÇÃO 3: Volumes e Métricas
st.markdown("### 🔍 Parte 3: Volumes e Métricas")

col1, col2 = st.columns(2)

with col1:
    num_contratacoes_mes = st.number_input(
        "📈 Contratações por mês (média)",
        min_value=0,
        max_value=1000,
        value=10,
        step=1
    )
    
    num_treinamentos_ano = st.number_input(
        "📚 Treinamentos realizados por ano",
        min_value=0,
        max_value=10000,
        value=50,
        step=10
    )
    
    tempo_triagem_cv = st.slider(
        "⏱️ Tempo médio para triar 1 currículo (minutos)",
        min_value=1,
        max_value=60,
        value=10
    )

with col2:
    tickets_rh_mes = st.number_input(
        "🎫 Tickets/chamados de RH por mês",
        min_value=0,
        max_value=10000,
        value=100,
        step=10,
        help="Dúvidas sobre benefícios, férias, políticas, etc"
    )
    
    taxa_turnover = st.slider(
        "📊 Taxa de turnover anual (%)",
        min_value=0,
        max_value=100,
        value=15,
        help="Percentual de colaboradores que saem por ano"
    )
    
    orcamento_rh = st.select_slider(
        "💰 Orçamento disponível para projetos",
        options=["Muito Limitado", "Limitado", "Moderado", "Bom", "Excelente"]
    )

st.markdown("---")

# SEÇÃO 4: Dores Específicas
st.markdown("### 💭 Parte 4: Principais Dores")

dor_principal = st.text_area(
    "🚨 Qual o maior gargalo/dor do RH hoje?",
    placeholder="Ex: Alto volume de tickets repetitivos que consome 40% do tempo da equipe...",
    height=100
)

processos_manuais = st.text_area(
    "🔄 Quais processos ainda são muito manuais?",
    placeholder="Ex: Consolidar relatórios de múltiplas planilhas, aprovar solicitações uma por uma...",
    height=100
)

# SEÇÃO 5: Contexto Técnico
with st.expander("⚙️ Contexto Técnico (opcional mas recomendado)"):
    sistemas_rh = st.multiselect(
        "Sistemas de RH que vocês usam:",
        ["SAP SuccessFactors", "Workday", "Oracle HCM", "Gupy", "Kenoby", 
         "ADP", "BambooHR", "Personio", "Sistema proprietário", "Excel/Planilhas", "Outro"]
    )
    
    dados_disponiveis = st.multiselect(
        "Dados que o RH tem acesso:",
        ["Histórico de contratações", "Avaliações de desempenho", 
         "Cursos realizados", "Tickets de atendimento", 
         "Pesquisas de clima", "Taxa de turnover", "Tempo de permanência",
         "Custo por contratação", "NPS interno", "Descrições de cargos"]
    )
    
    maturidade_ia = st.radio(
        "Maturidade em IA:",
        ["Não usamos IA ainda", "Temos pilotos em teste", "Já usamos IA em produção"]
    )

st.markdown("---")

# SEÇÃO 6: Priorização
st.markdown("### 🎯 Parte 5: Priorização")

col1, col2 = st.columns(2)

with col1:
    urgencia = st.select_slider(
        "⚡ Urgência de implementação:",
        options=["Exploratório", "Planejamento 2025", "Curto Prazo (3 meses)", "Urgente"]
    )

with col2:
    foco = st.radio(
        "🎯 Foco principal:",
        ["Reduzir custos", "Aumentar eficiência", "Melhorar experiência do colaborador", 
         "Escalar operação sem aumentar time"]
    )

# Botão de Análise
st.markdown("---")

if st.button("🔍 Identificar Oportunidades de IA", type="primary", use_container_width=True):
    
    if not processos_rh or not dor_principal:
        st.error("❌ Por favor, selecione pelo menos 1 processo e descreva a principal dor")
    else:
        with st.spinner("🧠 Analisando processos de RH com IA especializada..."):
            
            # Monta contexto
            contexto = f"""
EMPRESA: {nome_empresa if nome_empresa else "Não informado"}
SETOR: {setor_empresa}

📊 MÉTRICAS:
- Colaboradores totais: {num_colaboradores:,}
- Equipe de RH: {tamanho_equipe_rh} pessoas
- Contratações/mês: {num_contratacoes_mes}
- Treinamentos/ano: {num_treinamentos_ano}
- Tickets RH/mês: {tickets_rh_mes}
- Tempo triagem CV: {tempo_triagem_cv} min
- Taxa de turnover: {taxa_turnover}%
- Orçamento: {orcamento_rh}

🎯 PROCESSOS GERENCIADOS:
{chr(10).join(f"- {p}" for p in processos_rh)}

🚨 DORES:
Principal: {dor_principal}
Processos manuais: {processos_manuais}

⚙️ INFRAESTRUTURA:
Sistemas: {', '.join(sistemas_rh) if sistemas_rh else 'Não informado'}
Dados disponíveis: {', '.join(dados_disponiveis) if dados_disponiveis else 'Não informado'}
Maturidade IA: {maturidade_ia}

🎪 PRIORIZAÇÃO:
Urgência: {urgencia}
Foco: {foco}
"""

            prompt = f"""{contexto}

Você é um consultor especialista em IA aplicada a RH de empresas.

TAREFA:
Identifique as 3 MELHORES oportunidades de IA para o RH desta empresa, considerando:
1. Alinhamento com as dores apresentadas
2. ROI (retorno sobre investimento)
3. Viabilidade técnica
4. Impacto no objetivo: {foco.lower()}

Para CADA oportunidade, forneça:

---

## 🎯 OPORTUNIDADE #[1/2/3]: [NOME DA SOLUÇÃO]

### 📌 Resumo Executivo
[1 frase impactante sobre o que resolve]

### 💰 Impacto Financeiro Estimado

**Economia direta:**
- Redução de horas: [X horas/mês] × R$ [custo/hora] = **R$ [Y] mil/ano**

**Ganhos indiretos:**
- [Ex: Redução de 30% no tempo de contratação]
- [Ex: Aumento de 15% na satisfação dos colaboradores]

**ROI:** Payback em [X] meses

### 🎯 Como Resolve as Dores

[Conecte ESPECIFICAMENTE com as dores mencionadas]

### ⚙️ Solução Técnica

**Tecnologia:**
- [Ex: Chatbot com LLM (GPT-4 ou Claude) + base de conhecimento]
- [Ex: Sistema de triagem automática com NLP]

**Integração:**
- Sistemas: [Quais sistemas precisam integrar]
- Dados necessários: [Listar]

### 📅 Plano de Implementação

**Fase 1 - Piloto (Semanas 1-4):**
- [Passo específico 1]
- [Passo específico 2]

**Fase 2 - Escala (Meses 2-3):**
- [Passo específico 1]
- [Passo específico 2]

**Esforço:**
- Time: [X pessoas] 
- Duração: [Y semanas/meses]
- Fornecedores: [Se precisa de parceiros externos]

### ⚠️ Pré-requisitos e Riscos

**Pré-requisitos:**
- ✅ [Ex: Documentação de processos atualizada]
- ✅ [Ex: Aprovação da diretoria]

**Riscos:**
- ⚠️ [Risco 1] → Mitigação: [Como resolver]
- ⚠️ [Risco 2] → Mitigação: [Como resolver]

### 🏆 Casos de Sucesso

**Empresas similares que implementaram:**
- [Empresa X no setor Y]: [Resultado obtido]
- [Empresa Z]: [Resultado obtido]

### 📊 KPIs de Sucesso

- [Métrica 1]: Reduzir de [X] para [Y]
- [Métrica 2]: Aumentar de [X] para [Y]

---

[Repetir estrutura para oportunidades #2 e #3]

---

## 🏁 RECOMENDAÇÃO FINAL

### 🥇 Comece por: [Qual das 3]

**Por quê:**
[2-3 razões baseadas em urgência + impacto + viabilidade]

### 📋 Próximos Passos (Próximas 2 Semanas)

**Semana 1:**
- [ ] [Ação específica]
- [ ] [Ação específica]

**Semana 2:**
- [ ] [Ação específica]

### 💡 Considerações Estratégicas

[Insights sobre como essas iniciativas se conectam com transformação digital]

---

**Relatório gerado em:** {datetime.now().strftime("%d/%m/%Y às %H:%M")}
"""

            try:
                client = anthropic.Anthropic(api_key=st.secrets["ANTHROPIC_API_KEY"])
                
                message = client.messages.create(
                    model="claude-sonnet-4-20250514",
                    max_tokens=4000,
                    temperature=0.7,
                    messages=[{"role": "user", "content": prompt}]
                )
                
                resultado = message.content[0].text
                
                # Exibe resultado
                st.success("✅ Análise concluída! Oportunidades identificadas com sucesso.")
                st.markdown("---")
                
                # Resultado em tabs
                tab1, tab2 = st.tabs(["📊 Relatório Completo", "📥 Download"])
                
                with tab1:
                    st.markdown(resultado)
                
                with tab2:
                    st.markdown("### Baixe o relatório:")
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        nome_arquivo = nome_empresa.lower().replace(" ", "_") if nome_empresa else "empresa"
                        st.download_button(
                            "📄 Baixar Markdown (.md)",
                            resultado,
                            file_name=f"oportunidades_ia_rh_{nome_arquivo}_{datetime.now().strftime('%Y%m%d')}.md",
                            mime="text/markdown",
                            use_container_width=True
                        )
                    
                    with col2:
                        apresentacao = f"""
OPORTUNIDADES DE IA - RH
{'='*50}

Empresa: {nome_empresa if nome_empresa else "Não informado"}
Setor: {setor_empresa}
Data: {datetime.now().strftime('%d/%m/%Y')}

{resultado}

{'='*50}
Gerado por AI Opportunity Finder
"""
                        st.download_button(
                            "📊 Baixar Texto (.txt)",
                            apresentacao,
                            file_name=f"relatorio_rh_{datetime.now().strftime('%Y%m%d')}.txt",
                            use_container_width=True
                        )
                
                # Call to action
                st.markdown("---")
                st.markdown("### 🚀 Próximos Passos Recomendados")
                st.info("""
                1. **Compartilhe** este relatório com liderança de RH
                2. **Agende** workshop de validação (1-2h)
                3. **Selecione** 1 oportunidade para piloto
                4. **Defina** squad multidisciplinar (RH + TI + Dados)
                """)
                
            except Exception as e:
                st.error(f"❌ Erro ao gerar análise: {str(e)}")
                
                with st.expander("🔍 Ver detalhes do erro"):
                    st.code(str(e))
                    st.markdown("""
                    **Possíveis causas:**
                    - API key do Anthropic não configurada
                    - Limite de tokens excedido
                    - Problema de conexão
                    
                    **Solução:** Verifique a configuração da API key
                    """)

# Sidebar
with st.sidebar:
    st.markdown("### 📚 Sobre")
    st.markdown("""
    Ferramenta que usa **IA (Claude Sonnet 4)** para:
    
    ✅ Analisar processos de RH  
    ✅ Identificar oportunidades de IA  
    ✅ Estimar ROI e viabilidade  
    ✅ Sugerir plano de implementação
    
    ---
    
    ### 💡 Dicas
    
    - Seja específico nas dores
    - Informe volumes reais
    - Marque todos processos relevantes
    
    ---
    
    ### 🔒 Privacidade
    
    Seus dados NÃO são armazenados.  
    Tudo é processado em tempo real.
    """)
    
    st.markdown("---")
    st.caption(f"v1.0 | {datetime.now().strftime('%b/%Y')}")

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center'>"
    "🤖 <b>AI Opportunity Finder</b> | Powered by Claude AI"
    "</div>",
    unsafe_allow_html=True
)
