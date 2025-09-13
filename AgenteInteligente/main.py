'''
  3 agentes para diagnosticar e corrigir um bug de login.
- detetive: investiga a causa-raiz
- construtor: propõe a correção
- verificador: testa e valida
'''
# 1) Imports e configuração básica
from langchain_google_genai import ChatGoogleGenerativeAI
from crewai import Agent, Task, Crew, Process, LLM
'''Objetos principais do CrewAI:
- Agent: define papel, objetivo e LLM de um "agente"
- Task: descreve o que fazer e qual saída esperamos
- Crew: orquestra agentes e tarefas
- Process: define se a execução é sequencial ou paralela
- LLM: fábrica para configurar o modelo que os agentes usarão'''

import os 
os.environ["GOOGLE_API_KEY"] = "AIzaSyABM5wMd4WcirNJmXR0Kn2ubSe08oZcPvc"

llm = LLM(model='gemini/gemini-2.0-flash-lite', verbose=True, temperature=0.4, api_key= os.environ["GOOGLE_API_KEY"])
'''Instancia o modelo que será usado pelos agentes.
- model: nome do modelo Gemini
- verbose: log detalhado
- temperature: 0.4 dá respostas mais estáveis
- api_key: chave lida do ambiente (linha acima)'''

# 2) Definição dos agentes
'''Cada Agent recebe um papel (role), objetivo (goal) e um breve backstory.'''
detetive = Agent(
    role='detetive de bugs',                          # papel do agente
    goal='descobrir a causa-raiz do erro de login',   # objetivo
    backstory='especialista em diagnóstico rápido',   # contexto/estilo de atuação
    verbose=True,                                     # exibe logs do agente
    llm=llm                                           # LLM compartilhado
)

construtor = Agent(
    role='construtor de soluções',
    goal='propor a correção mais simples e segura',
    backstory='focado em correções mínimas e eficazes',
    verbose=True,
    llm=llm
)

verificador = Agent(
    role='verificador de qualidade',
    goal='testar e garantir que o bug não volte',
    backstory='cria cenários de teste claros e objetivos',
    verbose=True,
    llm=llm
)
# 3) Definição das tarefas
'''Cada Task descreve: o que fazer (description), o que entregar (expected_output)
e quem executa (agent).'''
tarefa_investigar = Task(
    description='Investigar falhas intermitentes no login e listar passos para reproduzir.',
    expected_output='lista de hipóteses, passos de reprodução e possíveis pontos no código',
    agent=detetive
)

tarefa_corrigir = Task(
    description='Propor a correção mais simples, explicar impacto e riscos.',
    expected_output='patch sugerido (em alto nível) e plano de rollback',
    agent=construtor
)

tarefa_testar = Task(
    description='Definir plano de testes (positivo/negativo) e critérios de aceite.',
    expected_output='checklist de testes e definição de “pronto”',
    agent=verificador
)
# 4) Coordenação (Crew) 
'''O Crew junta os agentes e as tarefas e define o fluxo de execução'''
crew = Crew(
    agents=[detetive, construtor, verificador],                # ordem dos agentes
    tasks=[tarefa_investigar, tarefa_corrigir, tarefa_testar], # ordem das tarefas
    process=Process.sequential,                                # executa em sequência
    verbose=True
)
# 5) Execução 
'''Dispara o pipeline e imprime o resultado final agregado.'''
resultado = crew.kickoff()
print(resultado)